Coding Standards – C# 12 / .NET 8
1. Naming
Element	Convention	Example
Classes, records, interfaces	PascalCase	CustomerService, IInvoiceRepository
Methods, properties, events	PascalCase	CalculateTotal(), IsPaid
Parameters, local variables	camelCase	customerId, totalAmount
Private fields	_camelCase	_context, _logger
Constants	UPPER_SNAKE_CASE	MAX_RETRY_COUNT
Enums	PascalCase (without the Enum suffix)	InvoiceStatus
2. Formatting
Line endings: \n (LF), UTF-8 encoding.
Indentation: 4 spaces, not tabs.
Maximum line length: 120 characters.
Opening braces on a new line (Allman style) for types and methods; for simple properties, braces may be on the same line.