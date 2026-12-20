using System;
using System.IO;
using System.Linq;
using Mono.Cecil;
using Mono.Cecil.Cil;
using static Mono.Cecil.Cil.OpCodes;
using I = Mono.Cecil.Cil.Instruction;

public static class NorskPatcher {
    public static System.Collections.Generic.IEnumerable<string> TargetDLLs { get { yield return "Assembly-CSharp.dll"; } }
    static MethodDefinition Method(TypeDefinition t,string n) {return t.Methods.Single(m=>m.Name==n);}
    static FieldDefinition Field(TypeDefinition t,string n) {return t.Fields.Single(f=>f.Name==n);}
    static MethodReference CallIn(MethodDefinition m,string n) {
        return m.Body.Instructions.Select(i=>i.Operand).OfType<MethodReference>().First(r=>r.Name==n);
    }
    static void Prefix(MethodDefinition m,params I[] code) {
        var start=m.Body.Instructions.First();
        foreach(var i in code) m.Body.GetILProcessor().InsertBefore(start,i);
    }
    static string Hash(string p) {
        using(var h=System.Security.Cryptography.SHA256.Create())return BitConverter.ToString(h.ComputeHash(File.ReadAllBytes(p))).Replace("-", "").ToLowerInvariant();
    }
    public static void Patch(AssemblyDefinition assembly) {
        var mod=assembly.MainModule;
        var managed=BepInEx.Paths.ManagedPath;
        var gameHash=Hash(Path.Combine(managed,"Assembly-CSharp.dll"));
        if(gameHash!="bebe35ed89af3fac7e68b1adc7352eefc92ebd4ee633c580b63c7f88d2f5992f" && gameHash!="f828f7ea7ad646ca37a73de4c9ea2d15fc633109130865e98eb2c14942876fd5")
            throw new IOException("Ukjent Yooka-Laylee-utgave. Norsk er ikke lastet.");
        var english=Path.Combine(Path.GetDirectoryName(managed),"StreamingAssets/AssetBundles/text.en_gb");
        var expectedEnglish=gameHash=="f828f7ea7ad646ca37a73de4c9ea2d15fc633109130865e98eb2c14942876fd5"?"c8bf32df12bb497386cfb5fb2eac10aa334566121f1b4654f990a6741272fc8b":"3b8e4127e07ad3ac83ba087dde26122c4e334c608d681a383e0f0988c93171e6";
        if(Hash(english)!=expectedEnglish)throw new IOException("Original språkfil er endret. Norsk er ikke lastet.");
        var helper=ModuleDefinition.ReadModule(Path.Combine(managed,"YookaNorsk.dll")).GetType("YookaNorsk");
        var active=mod.ImportReference(Method(helper,"Active"));
        var choose=mod.ImportReference(Method(helper,"Choose"));
        var menu=mod.GetType("FrontendLanguageScreenController");
        var text=mod.GetType("TextManager");
        var selected=Field(menu,"m_selectedLanguage");
        var setup=Field(menu,"m_languageSetup");
        var data=Field(mod.GetType("LanguageSetup"),"data");
        var label=Method(menu,"SetLanguageText");
        var move=Method(menu,"OnLanguageChanged");
        var change=Method(menu,"ChangeLanguage");
        var current=Method(menu,"GetCurrentLanguage");
        // Extend only the right arrow and rightward movement bounds.
        foreach(var m in new[]{label,move}) {
            var len=m.Body.Instructions.Last(i=>i.OpCode==Ldlen).Next;
            if(len.OpCode!=Conv_I4 || len.Next.OpCode!=Ldc_I4_1) throw new IOException();
            var il=m.Body.GetILProcessor();
            il.InsertAfter(len,I.Create(Add));
            il.InsertAfter(len,I.Create(Ldc_I4_1));
        }
        Func<I[]> count=()=>new[]{I.Create(Ldarg_0),I.Create(Ldfld,setup),I.Create(Ldfld,data),I.Create(Ldlen),I.Create(Conv_I4)};
        Func<I[]> pair=()=>new[]{I.Create(Ldarg_0),I.Create(Ldfld,selected)}.Concat(count()).ToArray();
        Prefix(label,pair().Concat(new[]{
            I.Create(Bne_Un,label.Body.Instructions.First()),I.Create(Ldarg_0),I.Create(Ldfld,Field(menu,"m_languageText")),
            I.Create(Ldstr,"< Norsk bokmål"),I.Create(Callvirt,CallIn(label,"set_text")),I.Create(Ret)}).ToArray());
        // Never index the physical array at the virtual slot, even on write failure.
        var first=change.Body.Instructions.First();
        var reload=change.Body.Instructions.Single(i=>i.OpCode==Callvirt && ((MethodReference)i.Operand).Name=="ReloadText").Previous;
        var check=I.Create(Ldloc_0);
        Prefix(change,pair().Concat(new[]{
            I.Create(Ceq),I.Create(Dup),I.Create(Call,choose),I.Create(Pop),
            I.Create(Brfalse,first),I.Create(Call,CallIn(change,"get_instance")),I.Create(Stloc_0),
            check,I.Create(Brtrue,reload),I.Create(Ret)}).ToArray());
        Prefix(current,new[]{I.Create(Call,active),I.Create(Brfalse,current.Body.Instructions.First()),I.Create(Ldarg_0)}
            .Concat(count()).Concat(new[]{I.Create(Stfld,selected),I.Create(Ret)}).ToArray());
        var lang=Method(text,"GetLanguage");
        Prefix(lang,I.Create(Call,active),I.Create(Brfalse,lang.Body.Instructions.First()),I.Create(Ldc_I4,26),I.Create(Ret));
        var locale=Method(text,"GetLocale");
        Prefix(locale,I.Create(Ldarg_1),I.Create(Ldc_I4,26),I.Create(Bne_Un,locale.Body.Instructions.First()),I.Create(Ldstr,"en_gb"),I.Create(Ret));
        var load=Method(text,"LoadTables");
        foreach(var ret in load.Body.Instructions.Where(i=>i.OpCode==Ret).ToArray()) {
            var il=load.Body.GetILProcessor();
            ret.OpCode=Nop;var cursor=ret;
            foreach(var i in new[]{I.Create(Ldarg_0),I.Create(Ldfld,Field(text,"tables")),I.Create(Ldarg_0),I.Create(Ldfld,Field(text,"stringData")),I.Create(Call,mod.ImportReference(Method(helper,"Apply"))),I.Create(Ret)}){il.InsertAfter(cursor,i);cursor=i;}
        }
    }
}
