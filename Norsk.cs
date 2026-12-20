using System.IO;
using UnityEngine;

public static class Norsk {
    static string Flag { get { return Application.dataPath + "/Managed/Norsk.valg"; } }
    public static bool Active() {
        return File.Exists(Flag) && File.Exists(Application.streamingAssetsPath + "/AssetBundles/text.nb_no");
    }
    public static bool Choose(bool enable) {
        try {
            if (enable) File.WriteAllText(Flag, "nb_no");
            else if (File.Exists(Flag)) File.Delete(Flag);
        } catch (System.Exception e) { Debug.LogError(e); }
        return Active();
    }
}
