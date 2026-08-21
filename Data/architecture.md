arget Architecture – .NET 8

The application is built using a layered architecture with elements of Domain-Driven Design (DDD).

Layer Overview
Layer	Responsibility	Technology
Presentation	UI, user interaction	WPF / ASP.NET Core Blazor
Application	Use case orchestration, DTOs, validation	MediatR, FluentValidation
Domain	Entities, value objects, aggregates, repository interfaces	Plain C# classes, no external dependencies
Infrastructure	Repository implementations, external services, EF Core, logging	Entity Framework Core, Serilog
Key Principles
Dependencies point inward – the Infrastructure layer depends on the Domain and Application layers, not the other way around.
Aggregates – for example, Invoice acts as an aggregate root and is responsible for maintaining the consistency of its line items.
CQRS – separate query models (ReadModels) are used for reads, while commands are used for writes.
Dependency Injection – all dependencies are registered in the DI container (Microsoft.Extensions.DependencyInjection).