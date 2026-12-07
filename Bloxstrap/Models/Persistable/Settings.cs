using System.Collections.ObjectModel;

namespace Bloxstrap.Models.Persistable
{
    public class Settings
    {
        // bloxstrap configuration
        public BootstrapperStyle BootstrapperStyle { get; set; } = BootstrapperStyle.FluentDialog;
        public BootstrapperIcon BootstrapperIcon { get; set; } = BootstrapperIcon.IconBloxstrap;
        public string BootstrapperTitle { get; set; } = App.ProjectName;
        public string BootstrapperIconCustomLocation { get; set; } = "";
        public Theme Theme { get; set; } = Theme.Dark;
        [JsonIgnore(Condition = JsonIgnoreCondition.WhenWritingDefault)]
        public bool DeveloperMode { get; set; } = false;
        public bool CheckForUpdates { get; set; } = true;

        /// <summary>
        /// The release tag the user last said no to, so they aren't asked about the same update on every launch
        /// </summary>
        public string DeclinedUpdateVersion { get; set; } = "";
        public bool ConfirmLaunches { get; set; } = false;
        public string Locale { get; set; } = "nil";
        public bool UseFastFlagManager { get; set; } = true;
        public bool WPFSoftwareRender { get; set; } = false;
        public bool EnableAnalytics { get; set; } = false;
        public bool BackgroundUpdatesEnabled { get; set; } = false;
        public bool DebugDisableVersionPackageCleanup { get; set; } = false;
        public string? SelectedCustomTheme { get; set; } = null;
        public WebEnvironment WebEnvironment { get; set; } = WebEnvironment.Production;

        // integration configuration
        public bool EnableActivityTracking { get; set; } = true;
        public bool UseDiscordRichPresence { get; set; } = true;
        public bool HideRPCButtons { get; set; } = true;
        public bool ShowAccountOnRichPresence { get; set; } = false;
        public bool ShowDiscordServerButton { get; set; } = true;

        /// <summary>
        /// The player's own text for the Discord status's top line (normally the game's name). Empty keeps the normal text
        /// </summary>
        public string DiscordCustomDetails { get; set; } = "";

        /// <summary>
        /// The player's own text for the Discord status's second line (normally who made the game). Empty keeps the normal text
        /// </summary>
        public string DiscordCustomState { get; set; } = "";
        public bool ShowServerDetails { get; set; } = false;
        public ObservableCollection<CustomIntegration> CustomIntegrations { get; set; } = new();

        // sonaria tools
        public bool TickTrackerEnabled { get; set; } = true;
        public bool TickTrackerOnlyInCos { get; set; } = true;
        /// <summary>
        /// Off until the user switches it on (on by default before 3.5.5)
        /// </summary>
        public bool DamageCounterEnabled { get; set; } = false;

        /// <summary>
        /// Sends each KILL CONFIRMED (your Roblox user ID and the time) to the Kosers of Sonaria kill leaderboard.
        /// On unless the player switches it off, in the installer or in settings. See PRIVACY.md.
        /// </summary>
        public bool KillLeaderboardEnabled { get; set; } = true;

        /// <summary>
        /// A sound played each time the kill tracker sees KILL CONFIRMED. Off until the user switches it on.
        /// </summary>
        public bool KillSoundEnabled { get; set; } = false;

        /// <summary>
        /// The sound file (mp3 or wav) the user chose as their kill sound. Empty for none: there is no built-in sound.
        /// </summary>
        public string KillSoundPath { get; set; } = "";

        /// <summary>
        /// 0 to 100
        /// </summary>
        public int KillSoundVolume { get; set; } = 70;

        /// <summary>
        /// Roblox's own maximum frame rate, set before each launch. 0 leaves Roblox's setting alone.
        /// </summary>
        public int FramerateLimit { get; set; } = 320;

        /// <summary>
        /// A picture or GIF the user chose to show behind the launch menu. Empty for none.
        /// </summary>
        public string LaunchMenuBackground { get; set; } = "";

        // mod preset configuration
        public bool UseDisableAppPatch { get; set; } = false;
    }
}
