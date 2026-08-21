# VB6 to .NET (C#) Migration Specifics

This document helps identify and solve common problems when translating code from VB6 to C#.

## 1. Data Types

| VB6 | .NET (C#) | Notes |
|-----|-----------|-------|
| `Integer` | `int` (32-bit) | VB6 Integer is 16-bit, but `int` is usually used for small values |
| `Long` | `long` (64-bit) | VB6 Long is 32-bit, so pay attention to the range |
| `Single` / `Double` | `float` / `double` | no change |
| `Currency` | `decimal` | precision to 4 decimal places |
| `String` | `string` | in C#, string is a reference type and immutable |
| `Variant` | `object` / `dynamic` | avoid in new code; use a specific type |
| `Date` | `DateTime` / `DateOnly` | use `DateOnly` for dates without a time component |

## 2. Collections

- VB6 `Collection` → `List<T>` or `Dictionary<TKey, TValue>`.
- Arrays with `LBound` / `UBound` → standard C# arrays with zero-based indexing; use `Array.Length`.
- `For Each` → `foreach` in C#.

## 3. Events and Callbacks

- VB6 `Event` → C# `event` with delegates.
- `WithEvents` → assign event handlers using `+=`.
- `RaiseEvent` → raise the event using `?.Invoke()`.

## 4. Modules and Global Variables

- VB6 modules (`.bas`) → static classes in C#.
- Global variables → move them to configuration classes or dependency injection.
- `Public` in a module → `public static`.

## 5. Exceptions

- `On Error Resume Next` → **there is no direct equivalent**; the logic must be rewritten using structured `try-catch`.
- `Err.Number` → in C#, use the `Exception.HResult` or custom error codes.

## 6. File Handling

- `Open`, `Print`, `Input` → `File.ReadAllText`, `StreamReader`, `JsonSerializer`, etc.

## 7. GUI

- VB6 controls (`TextBox`, `CommandButton`) → equivalent controls in WinForms/WPF.
- `Control.Visible` → `Visibility` in WPF (or `Visible` in WinForms).