# CustomerDescriptor

## Overview

CustomerDescriptor will be a tool to describing marketing audience by demography, behavior etc.

## Data Model

The data model consists of the following interconnected entities:

### Customer

The main customer entity containing core demographic information:

```python
class Customer:
    customer_id: int
    age: int
    sex: Literal["male", "female"]
    address: Address
    marketing_agreement: MarketingAgreement
    contact_details: ContactDetails
    products: List[Product]
    activities: List[Activity]
```

### Address

Customer address information with geographic and postal details:

```python
class Address:
    city: Optional[str]
    country: COUNTRY
    city_size: Optional[int]
    state: str
    postal_code: Optional[str]
```

### ContactDetails

Validation flags for customer contact information:

```python
class ContactDetails:
    is_valid_phone_number: bool
    is_valid_email: bool
    is_valid_mobile_app: bool
```

### MarketingAgreement

Customer preferences for marketing communications:

```python
class MarketingAgreement:
    is_agreed: bool
    is_agreed_email: bool
    is_agreed_sms: bool
    is_agreed_push: bool
    is_agreed_phone: bool
```

### Product

Financial products owned by the customer:

```python
class Product:
    is_active: bool
    role: Literal["main", "co"]
    start_date: datetime
    end_date: Optional[datetime]
    balance: Decimal
    currency: CURRENCY
    cards: List[Card]
    transactions: List[Transaction]
```

### Card

Payment cards associated with products:

```python
class Card:
    layout: str
    is_active: bool
    start_date: datetime
    end_date: Optional[datetime]
    transactions: List[Transaction]
```

### Transaction

Financial transactions:

```python
class Transaction:
    timestamp: datetime
    amount: Decimal
    currency: CURRENCY
    is_outcome: bool
    transaction_type: str
```

### Activity

Customer activity tracking:

```python
class Activity:
    logins: Optional[int]
    applications: Optional[int]
```

### Analytics

Model analytics and scoring information:

```python
class Analytics:
    model_name: str
    score: Decimal
    model_goal: str
    scoring_date: datetime
```

## Model Relationships

```mermaid
classDiagram
direction TB

    class Customer {
        -customer_id: int
        -age: int
        -sex: Literal["male", "female"]
        -address: Address
        -marketing_agreement: MarketingAgreement
        -contact_details: ContactDetails
        -products: List[Product]
        -activities: List[Activity]
    }

    class Address {
        -city: Optional[str]
        -country: COUNTRY
        -city_size: Optional[int]
        -state: str
        -postal_code: Optional[str]
    }

    class ContactDetails {
        -is_valid_phone_number: bool
        -is_valid_email: bool
        -is_valid_mobile_app: bool
    }

    class MarketingAgreement {
        -is_agreed: bool
        -is_agreed_email: bool
        -is_agreed_sms: bool
        -is_agreed_push: bool
        -is_agreed_phone: bool
    }

    class Product {
        -is_active: bool
        -role: Literal["main", "co"]
        -start_date: datetime
        -end_date: Optional[datetime]
        -balance: Decimal
        -currency: CURRENCY
        -cards: List[Card]
        -transactions: List[Transaction]
    }

    class Card {
        -layout: str
        -is_active: bool
        -start_date: datetime
        -end_date: Optional[datetime]
        -transactions: List[Transaction]
    }

    class Transaction {
        -timestamp: datetime
        -amount: Decimal
        -currency: CURRENCY
        -is_outcome: bool
        -transaction_type: str
    }

    class Activity {
        -logins: Optional[int]
        -applications: Optional[int]
    }

    Customer "1" *-- "1" Address
    Customer "1" *-- "1" MarketingAgreement
    Customer "1" *-- "1" ContactDetails
    Customer "1" *-- "0..*" Product
    Customer "1" *-- "0..*" Activity
    Product "1" *-- "0..*" Card
    Product "1" *-- "0..*" Transaction
    Card "1" *-- "0..*" Transaction
```

## Key Features

1. **Type Safety**: All models use Python type hints and Pydantic for runtime validation
2. **Comprehensive Validation**: Age ranges, string lengths, and patterns are well-defined
3. **Modular Design**: Clear separation of concerns with dedicated files for each entity
4. **No Circular Dependencies**: Clean import graph with relative imports
5. **Documentation**: All models have docstrings and field descriptions
6. **Enums**: Country and currency codes are defined as Enums for better maintainability

## Usage

To use these models in your project:

```python
from model.customer import Customer
from model.address import Address
from model.contact_details import ContactDetails
from model.marketing_agreement import MarketingAgreement
from model.products import Product
from model.cards import Card
from model.transactions import Transaction
from model.activity import Activity
from model.analytics import Analytics

# Create customer instances
customer = Customer(
    customer_id=12345,
    age=35,
    sex="male",
    address=Address(...),
    marketing_agreement=MarketingAgreement(...),
    contact_details=ContactDetails(...),
    products=[Product(...)],
    activities=[Activity(...)]
)
```

## Code Quality

The codebase follows best practices:
- All imports are relative (from .xxx)
- No print statements in production code
- Consistent naming conventions
- Proper use of Optional types for nullable fields
- Decimal type for financial amounts
- Literal types for constrained string values
