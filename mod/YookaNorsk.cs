using System;
using System.IO;
using System.Text;
using System.Collections.Generic;


public static class YookaNorsk {
    static string Folder { get { return BepInEx.Paths.ManagedPath + "/"; } }
    static string Flag { get { return Folder + "Norsk.valg"; } }
    static Dictionary<string,Dictionary<int,string>> rows;
    public static bool Active() { return File.Exists(Flag) && File.Exists(Folder + "yooka-nb.tsv"); }
    public static bool Choose(bool enable) {
        try {
            if(enable)File.WriteAllText(Flag,"nb_no");
            else if(File.Exists(Flag))File.Delete(Flag);
        } catch(Exception e) { Console.WriteLine(e); }
        return Active();
    }
    public static void Apply(string[] groups,string[][] tables) {
        if(!Active())return;
        if(rows==null) {
            var parsed=new Dictionary<string,Dictionary<int,string>>();
            foreach(var line in File.ReadAllLines(Folder+"yooka-nb.tsv")) {
                var fields=line.Split('\t');
                if(fields.Length!=3)throw new IOException("Ugyldig norsk tekstfil");
                var key=Encoding.UTF8.GetString(Convert.FromBase64String(fields[0]));
                if(!parsed.ContainsKey(key))parsed.Add(key,new Dictionary<int,string>());
                parsed[key].Add(int.Parse(fields[1]),Encoding.UTF8.GetString(Convert.FromBase64String(fields[2])));
            }
            rows=parsed;
        }
        for(int g=0;g<groups.Length;g++) {
            Dictionary<int,string> translated;
            if(!rows.TryGetValue(groups[g],out translated) || tables[g]==null)continue;
            // Clone so the original language bundle remains unchanged in memory too.
            var result=(string[])tables[g].Clone();
            foreach(var entry in translated) {
                if(entry.Key<0||entry.Key>=result.Length)throw new IOException("Feil tekstversjon");
                result[entry.Key]=entry.Value;
            }
            tables[g]=result;
        }
    }
}
