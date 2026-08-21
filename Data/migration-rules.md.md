Migration Rules – VB6/WinForms → .NET

This document summarizes the mandatory rules for migrating legacy applications to the .NET 8+ platform.

1. Migration Approach
Incremental migration – a complete rewrite of the application all at once is not permitted. Migrate module by module.
Backward compatibility – during the transition, a bridge between the old and new systems must exist (e.g., through interfaces or web services).
Automated testing – before migration, create unit and integration tests for critical business scenarios.
2. Data Layer
Database schema migration – migrate from VB6 ADO/DAO to Entity Framework Core using a Code-First approach.
Legacy type support – map fields such as Currency, Date, etc. to decimal, DateTime, or, where appropriate, DateOnly in C#.
Transactions – use DbContext.Database.BeginTransaction instead of native SQL transactions.
3. Business Logic
Refactoring procedural code – convert procedural code to an object-oriented design with clear responsibilities (SRP).
Validation – use FluentValidation or DataAnnotations rather than implementing validation logic in the GUI.
Exceptions – replace On Error GoTo with structured try-catch-finally and custom exception types.
4. User Interface
Presentation layer separation – use the MVVM pattern for WPF or MVP for WinForms (.NET Core).
Components – replace standard controls (TextBox, ComboBox) with modern equivalents that support data binding.
5. Security
Authentication – migrate from custom authentication mechanisms to ASP.NET Core Identity or Windows Authentication.
Input handling – use parameters in SQL queries rather than string interpolation.
6. Documentation and Knowledge
Every migrated module must include updated documentation in the form of ADRs (Architecture Decision Records).
Regularly update this document with new knowledge gained during the migration.