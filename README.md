#CashMe
## Yet another accounting software
[![build status](https://gitlab.com/MaralAfris/CashMe/badges/master/build.svg)](https://gitlab.com/MaralAfris/CashMe/commits/master)
[![coverage report](https://gitlab.com/MaralAfris/CashMe/badges/master/coverage.svg)](https://gitlab.com/MaralAfris/CashMe/commits/master)

## Architecture
The software is separated in two parts: a server and a client
Each part has their own database.

## Databases
The server database contains common data that each client uses and updates.
In this case the system is expanded and maintained by the users while details
stay only available to clients.

The server database contains information like:
    - Banks
    - Stocks and their levels
    - Currencies
    - Categories
    - Payees

The clients contain:
    - Accounts
    - Transactions
    - Stocks owned
    - Private Categories
    - Private payees

### Server database filling
When a client creates a new payee for example and does not want it to be Private
then the payee is compared to the ones in the database. If it does not exist yet
then it will be assigned a unique ID which will be available to other clients.
Next time a client tries to add a payee, it will then find the previous payee
and match its transactions to it.
