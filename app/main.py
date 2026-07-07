from fastapi import FastAPI
app = FastAPI()


@app.get("/")
def home():
    return {
        "project": "Trading Quality Lab",
        "version": "1.0",
        "message": "Welcome!"
    }

@app.get("/accounts")
def get_accounts():
    return [
        {
            "accountId": "ACC01",
            "accountType": "House_account",
            "owner": "Lydia",
            "currency": "USD",
            "balance": 10000,
            "status": "Active"
        },
        {
            "accountId": "ACC02",
            "accountType": "Client_account",
            "owner": "Alice",
            "currency": "SGD",
            "balance": 25000,
            "status": "Inactive"
        }
    ]