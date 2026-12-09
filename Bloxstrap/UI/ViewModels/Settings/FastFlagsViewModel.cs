using System.Windows;
using System.Windows.Input;

using CommunityToolkit.Mvvm.Input;


namespace Bloxstrap.UI.ViewModels.Settings
{
    public class FastFlagsViewModel : NotifyPropertyChangedViewModel
    {
        public event EventHandler? OpenFlagEditorEvent;

        private void OpenFastFlagEditor() => OpenFlagEditorEvent?.Invoke(this, EventArgs.Empty);

        public ICommand OpenFastFlagEditorCommand => new RelayCommand(OpenFastFlagEditor);

        public Visibility CanShowFastFlagEditor => App.IsStudioInstalled ? Visibility.Visible : Visibility.Collapsed;

        public IReadOnlyList<string> FpsBoostLevels { get; } = Sonaria.FpsBoost.Labels.Values.ToList();

        public string SelectedFpsBoostLevel
        {
            get => Sonaria.FpsBoost.Labels[Sonaria.FpsBoost.Current];
            set
            {
                var match = Sonaria.FpsBoost.Labels.FirstOrDefault(x => x.Value == value);

                if (match.Value is null)
                    return;

                Sonaria.FpsBoost.Set(match.Key);
                OnPropertyChanged(nameof(FpsBoostDescription));
            }
        }

        public string FpsBoostDescription => Sonaria.FpsBoost.Descriptions[Sonaria.FpsBoost.Current];

        public IReadOnlyList<string> FramerateLimits { get; } = Sonaria.RobloxSettings.FramerateLimits.Select(Sonaria.RobloxSettings.GetLabel).ToList();

        public string SelectedFramerateLimit
        {
            get => Sonaria.RobloxSettings.GetLabel(App.Settings.Prop.FramerateLimit);
            set
            {
                int index = FramerateLimits.ToList().IndexOf(value);

                if (index >= 0)
                    App.Settings.Prop.FramerateLimit = Sonaria.RobloxSettings.FramerateLimits[index];
            }
        }

        public IReadOnlyList<string> GraphicsModes { get; } = Sonaria.FpsBoost.GraphicsModeLabels.Values.ToList();

        public string SelectedGraphicsMode
        {
            get => Sonaria.FpsBoost.GraphicsModeLabels[Sonaria.FpsBoost.CurrentGraphicsMode];
            set
            {
                var match = Sonaria.FpsBoost.GraphicsModeLabels.FirstOrDefault(x => x.Value == value);

                if (match.Value is not null)
                    Sonaria.FpsBoost.SetGraphicsMode(match.Key);
            }
        }

        public bool FixDisplayScaling
        {
            get => App.FastFlags.GetPreset("Rendering.DisableScaling") == "True";
            set => App.FastFlags.SetPreset("Rendering.DisableScaling", value ? "True" : null);
        }
    }
}
