namespace Bloxstrap.Sonaria
{
    public enum FpsBoostLevel
    {
        Off,
        Light,
        Balanced,
        Maximum
    }

    public enum GraphicsMode
    {
        Automatic,
        DirectX11,
        Vulkan,
        OpenGL
    }

    /// <summary>
    /// FPS boost in levels, built only from engine settings that are on Roblox's own allowlist
    /// (devforum.roblox.com/t/3966569). Anything off that list is ignored by Roblox, so it isn't used.
    /// Each level includes everything from the levels below it.
    ///
    ///  Light    - anti-aliasing off, grass off. Looks almost the same.
    ///  Balanced - plus lowest texture quality and simpler distant map models.
    ///  Maximum  - plus Roblox's render quality locked to its lowest and lighting updates paused.
    /// </summary>
    public static class FpsBoost
    {
        public static readonly IReadOnlyDictionary<FpsBoostLevel, string> Labels = new Dictionary<FpsBoostLevel, string>
        {
            { FpsBoostLevel.Off, "Off" },
            { FpsBoostLevel.Light, "Light" },
            { FpsBoostLevel.Balanced, "Balanced (recommended)" },
            { FpsBoostLevel.Maximum, "Maximum" }
        };

        public static readonly IReadOnlyDictionary<FpsBoostLevel, string> Descriptions = new Dictionary<FpsBoostLevel, string>
        {
            { FpsBoostLevel.Off, "Roblox runs with its normal graphics." },
            { FpsBoostLevel.Light, "Anti-aliasing and grass off. The game looks almost the same, and creatures are easier to spot in long grass." },
            { FpsBoostLevel.Balanced, "Light, plus the lowest texture quality and simpler distant map models. The best FPS for the smallest change in looks." },
            { FpsBoostLevel.Maximum, "Balanced, plus Roblox's render quality locked to its lowest and lighting updates paused. For low-end PCs: shadows and lighting can look stuck until you rejoin." }
        };

        public static readonly IReadOnlyDictionary<GraphicsMode, string> GraphicsModeLabels = new Dictionary<GraphicsMode, string>
        {
            { GraphicsMode.Automatic, "Automatic (Roblox chooses)" },
            { GraphicsMode.DirectX11, "DirectX 11" },
            { GraphicsMode.Vulkan, "Vulkan" },
            { GraphicsMode.OpenGL, "OpenGL" }
        };

        private const string MsaaOff = "1";
        private const string LowestTextures = "0";
        private const string LowestQuality = "1";

        /// <summary>
        /// Works the level out from the engine settings themselves, so it stays right
        /// if someone changes them in the engine settings editor
        /// </summary>
        public static FpsBoostLevel Current
        {
            get
            {
                bool light = Get("Rendering.MSAA") == MsaaOff
                    && Get("Rendering.Grass.Min") == "0"
                    && Get("Rendering.Grass.Max") == "0";

                bool balanced = light
                    && Get("Rendering.TextureQuality.OverrideEnabled") == "True"
                    && Get("Rendering.TextureQuality.Level") == LowestTextures
                    && Get("Rendering.MeshLOD.L0") == "0";

                bool maximum = balanced
                    && Get("Rendering.QualityLevel") == LowestQuality
                    && Get("Rendering.PauseVoxelizer") == "True";

                if (maximum)
                    return FpsBoostLevel.Maximum;

                if (balanced)
                    return FpsBoostLevel.Balanced;

                if (light)
                    return FpsBoostLevel.Light;

                return FpsBoostLevel.Off;
            }
        }

        public static void Set(FpsBoostLevel level)
        {
            App.Logger.WriteLine("FpsBoost::Set", $"Setting FPS boost to {level}");

            // clear everything first so going down a level removes the extras
            App.FastFlags.SetPreset("Rendering.MSAA", null);
            App.FastFlags.SetPreset("Rendering.Grass", null);
            App.FastFlags.SetPreset("Rendering.TextureQuality", null);
            App.FastFlags.SetPreset("Rendering.MeshLOD", null);
            App.FastFlags.SetPreset("Rendering.QualityLevel", null);
            App.FastFlags.SetPreset("Rendering.PauseVoxelizer", null);

            if (level >= FpsBoostLevel.Light)
            {
                App.FastFlags.SetPreset("Rendering.MSAA", MsaaOff);
                App.FastFlags.SetPreset("Rendering.Grass", "0");
            }

            if (level >= FpsBoostLevel.Balanced)
            {
                App.FastFlags.SetPreset("Rendering.TextureQuality.OverrideEnabled", "True");
                App.FastFlags.SetPreset("Rendering.TextureQuality.Level", LowestTextures);
                App.FastFlags.SetPreset("Rendering.MeshLOD", "0");
            }

            if (level >= FpsBoostLevel.Maximum)
            {
                App.FastFlags.SetPreset("Rendering.QualityLevel", LowestQuality);
                App.FastFlags.SetPreset("Rendering.PauseVoxelizer", "True");
            }
        }

        /// <summary>
        /// The boost from before 3.6.0 (anti-aliasing off, lowest textures). Used once on upgrade
        /// to move those players onto Balanced
        /// </summary>
        public static bool HadOldBoost =>
            Get("Rendering.MSAA") == MsaaOff
            && Get("Rendering.TextureQuality.OverrideEnabled") == "True"
            && Get("Rendering.TextureQuality.Level") == LowestTextures;

        public static GraphicsMode CurrentGraphicsMode
        {
            get
            {
                if (Get("Rendering.Mode.D3D11") == "True")
                    return GraphicsMode.DirectX11;

                if (Get("Rendering.Mode.Vulkan") == "True")
                    return GraphicsMode.Vulkan;

                if (Get("Rendering.Mode.OpenGL") == "True")
                    return GraphicsMode.OpenGL;

                return GraphicsMode.Automatic;
            }
        }

        public static void SetGraphicsMode(GraphicsMode mode)
        {
            App.FastFlags.SetPreset("Rendering.Mode", null);

            string? preset = mode switch
            {
                GraphicsMode.DirectX11 => "Rendering.Mode.D3D11",
                GraphicsMode.Vulkan => "Rendering.Mode.Vulkan",
                GraphicsMode.OpenGL => "Rendering.Mode.OpenGL",
                _ => null
            };

            if (preset is not null)
                App.FastFlags.SetPreset(preset, "True");
        }

        private static string? Get(string preset) => App.FastFlags.GetPreset(preset);
    }
}
