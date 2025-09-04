class Balance():

    def __init__(self):
        self.balance = 0
        
    def getBalance(self):
        return self.balance
    
    def setBalance(self, balanceIn):
        self.balance = balanceIn
        
class Transaction ():
    
    def __init__(self, nameIn, amountIn, typeIn):
        self.transactionName = nameIn
        self.transactionAmount = amountIn
        self.transactionType = typeIn
    
    def getName(self):
        return(self.transactionName)
        
    def getAmount(self):
        return(self.transactionAmount)
        
    def getType(self):
        return(self.transactionType)
        

sampleValues = [['Train Ticket', 6.50,'OUT'], ['Train Ticket', 6.50,'OUT'], ['Meal', 8.50,'OUT'], 
                ['Coffee', 41.35,'OUT'], ['Shoes', 6.10,'OUT'], ['Bus pass', 6.10,'OUT'], ['Dividends', 315.66,'IN']]
sampleCarry = [99.99] 

transactions = []

def createTransactions(transactions, sampleValues):
    
    for i in range(0, len(sampleValues)):
        transaction = Transaction(sampleValues[i][0], sampleValues[i][1], sampleValues[i][2])
        transactions.append(transaction)

    for i in range(0, len(transactions)):
        currentTransaction = transactions[i]
        print(currentTransaction.getName(), currentTransaction.getAmount(), currentTransaction.getType())
        
def calculateBalance(transactions, sampleCarry):
    balance = 0.00
    for i in range (0, len(transactions)):
        currentTransaction = transactions[i]
        if currentTransaction.getType() == 'OUT':
            print("subtracting ", currentTransaction.getAmount())
            balance -= currentTransaction.getAmount()
        elif currentTransaction.getType() == 'IN':
            print("adding ", currentTransaction.getAmount())
            balance += currentTransaction.getAmount()

    return balance

createTransactions(transactions, sampleValues)
print(calculateBalance(transactions, sampleCarry))

    