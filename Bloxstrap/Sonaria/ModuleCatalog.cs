namespace Bloxstrap.Sonaria
{
    /// <summary>
    /// The modules this version of the launcher knows about, pinned by version and SHA-256.
    /// </summary>
    public static class ModuleCatalog
    {
        public static readonly ModuleInfo TickTracker = new()
        {
            Id = "TickTracker",
            Name = "TickTracker",
            Version = "4.5.1",
            DownloadUrl = $"https://github.com/{App.ProjectRepository}/releases/download/ticktracker-4.5.1/TickTracker-4.5.1.zip",
            Sha256 = "ca53ebe0b099bb9b4f77e086c3f83e20b44b28ba1ec23f82b493aeef89312a87",
            EntryPoint = @"TickTracker\TickTracker.exe",
            SingleInstanceMutex = "TickTracker_single_instance"
        };

        public static readonly ModuleInfo DamageCounter = new()
        {
            Id = "DamageCounter",
            Name = "Damage Counter",
            Version = "1.0.6",
            DownloadUrl = $"https://github.com/{App.ProjectRepository}/releases/download/damagecounter-1.0.6/DamageCounter-1.0.6.zip",
            Sha256 = "5f2efd06797999347fb552fd2f0cf98c1b3ad8978144d150edc1e2ff1ac9a684",
            EntryPoint = @"DamageCounter\DamageCounter.exe",
            SingleInstanceMutex = "DamageCounter_single_instance"
        };
    }
}
