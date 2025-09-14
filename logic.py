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
        if typeIn in ['CARRY', 'OUT', 'IN']:
            self.transactionType = typeIn
        else:
            self.transactionType = "INVALID"
    
    def getName(self):
        return(self.transactionName)
        
    def getAmount(self):
        return(self.transactionAmount)
        
    def getType(self):
        return(self.transactionType)
   
class InvalidTypeException(Exception):
    pass     

sampleValues = [['Train Ticket', 6.50,'OUT'], ['Train Ticket', 6.50,'OUT'], ['Carry', 99.99, 'CARRY'], ['Meal', 8.50,'OUT'], 
                ['Coffee', 41.35,'OUT'], ['Shoes', 6.10,'OUT'], ['Bus pass', 6.10,'OUT'], ['Dividends', 315.66,'IN']
                #, ['Dividends', 315.66, 'noausndo'], ['aaassdead', 111111111, '112211221']
                ]
transactions = []

def createTransactions(transactions, sampleValues):
    
    for i in range(0, len(sampleValues)):
        transaction = Transaction(sampleValues[i][0], sampleValues[i][1], sampleValues[i][2])
        transactions.append(transaction)

    for i in range(0, len(transactions)):
        currentTransaction = transactions[i]
        print(currentTransaction.getName(), currentTransaction.getAmount(), currentTransaction.getType())
        
def calculateBalance(transactions):
    balance = 0.00
    for i in range (0, len(transactions)):
        currentTransaction = transactions[i]
        if currentTransaction.getType() == 'OUT':
            print("Out ", currentTransaction.getAmount())
            balance -= currentTransaction.getAmount()
        elif currentTransaction.getType() == 'IN':
            print("In ", currentTransaction.getAmount())
            balance += currentTransaction.getAmount()
        elif currentTransaction.getType() == 'CARRY':
            print("Carry ", currentTransaction.getAmount())
            balance += currentTransaction.getAmount()
        else:
            raise InvalidTypeException('Transaction has invalid type. Expected one of "IN", "OUT", "CARRY. Got: ' + currentTransaction.getType())
    
    return balance

createTransactions(transactions, sampleValues)
for i in range(0, len(transactions)):
    print(transactions[i].getType())
print(calculateBalance(transactions))

    