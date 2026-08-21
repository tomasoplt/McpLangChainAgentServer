WinForms to .NET (Core / WPF) Migration Specifics

This document describes the migration of the user interface from classic WinForms (.NET Framework) to modern .NET 8 using WPF or WinForms (cross-platform).

1. Target Technology Selection
WinForms (.NET Core) – use this option if the application is heavily dependent on legacy components and migrating to WPF would be too costly.
WPF – recommended for new applications with a rich UI, support for MVVM, data binding, and styling.
MAUI / Blazor Hybrid – optionally use for cross-platform applications.
2. Converting the Event-Driven Model to Data Binding (WPF)
In WinForms, logic is typically implemented in event handlers (Button.Click).
In WPF, use the command pattern (ICommand) and data binding:
Button → Command="{Binding SaveCommand}"
TextBox → Text="{Binding CustomerName, UpdateSourceTrigger=PropertyChanged}"
3. Working with Data Sources
WinForms: convert BindingSource and DataTable to ObservableCollection<T> and INotifyPropertyChanged.
Validation: instead of Validating events, use IDataErrorInfo or ValidationRule in WPF.
4. Appearance and Styling
.resx resource files → use ResourceDictionary for style dictionaries.
Fonts, colors, and sizes → define them as static resources (StaticResource).
5. Architectural Separation
WinForms MVP – passive view with a presenter.
WPF MVVM – the view model must not contain references to UI elements; communication should happen through data binding and messages (e.g., Messenger).
6. Third-Party Components
Replace legacy ActiveX/COM components with .NET libraries, or use interoperability (interop) if no alternative is available.
7. Localization
Instead of CurrentCulture and ResourceManager, use IStringLocalizer from ASP.NET Core (including for desktop applications).
8. UI Testing
For WPF, use TestStack.White or FlaUI.
For WinForms (.NET Core), WinAppDriver can be used.