class Balance():

    def __init__(self):
        self.balance = 0
        
    def getBalance(self):
        return self.balance
    
    def setBalance(self, balanceIn):
        self.balance = balanceIn
        
class Transaction ():
    
    def __init__(self):
        self.transactionName = 'DEFAULT'
        self.transactionAmount = 0.00
        self.transactionType = 'DEFAULT'
    
    def createTransaction(self, nameIn, amountIn, typeIn):
        self.transactionName = nameIn
        self.transactionAmount = amountIn
        self.transactionType = typeIn
    
    def getName(self):
        print(self.transactionName)
        
    def getAmount(self):
        print(self.transactionAmount)

sampleOut = [6.50, 6.50, 8.50, 41.35, 6.10, 6.10]
sampleIn = [315.66]
sampleCarry = [99.99] 

transactions = []

for i in range(0, len(sampleOut)):
    transaction = Transaction()
    transaction.createTransaction('sampleName',sampleOut[i], 'sampleType')
    transactions.append(transaction)

for i in range(0, len(transactions)-1):
    currentTransaction = transactions[i]
    currentTransaction.getName()
    currentTransaction.getAmount()
    