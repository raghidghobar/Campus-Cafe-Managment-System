import product

FILENAME = 'cafe.txt'


class Cafe:
    def __init__(self):
        self.__products = {}
        self.__sales = []

    def getProducts(self):
        return self.__products

    def recordSale(self, productId, quantity):
        if productId not in self.__products:
            return 'Product not found.'

        if quantity <= 0:
            return 'Invalid quantity.'

        selectedProduct = self.__products[productId]

        if quantity > selectedProduct.get_quantity():
            return 'Insufficient stock.'

        amount = quantity * selectedProduct.get_price()

        remainingQuantity = selectedProduct.get_quantity() - quantity

        selectedProduct.set_quantity(remainingQuantity)

        sale = {'productId': productId,
                'quantity': quantity,
                'amount': amount}

        self.__sales.append(sale)

        return 'Sale recorded successfully.'

    def showSummary(self):
        totalQuantitySold = 0
        totalRevenue = 0
        totalStock = 0
        totalStockValue = 0

        for sale in self.__sales:
            totalQuantitySold += sale['quantity']
            totalRevenue += sale['amount']

        for productId in self.__products:
            selectedProduct = self.__products[productId]

            quantity = selectedProduct.get_quantity()
            price = selectedProduct.get_price()

            totalStock += quantity
            totalStockValue += quantity * price

        print('Cafe Summary')
        print('-------------------------')
        print('Number of products:', len(self.__products))
        print('Number of sales:', len(self.__sales))
        print('Quantity sold:', totalQuantitySold)
        print('Total revenue:', totalRevenue)
        print('Remaining stock:', totalStock)
        print('Total stock value:', totalStockValue)

    def saveData(self):
        outputFile = open(FILENAME, 'w')

        for productId in self.__products:
            selectedProduct = self.__products[productId]

            name = selectedProduct.get_name()
            price = selectedProduct.get_price()
            quantity = selectedProduct.get_quantity()

            line = 'P|' + str(productId) + '|' + name + '|'
            line += str(price) + '|' + str(quantity)

            outputFile.write(line + '\n')

        for sale in self.__sales:
            line = 'S|' + str(sale['productId']) + '|'
            line += str(sale['quantity']) + '|'
            line += str(sale['amount'])

            outputFile.write(line + '\n')

        outputFile.close()

        print('Data saved successfully.')

    def loadData(self):
        try:
            inputFile = open(FILENAME, 'r')
            records = inputFile.readlines()
            inputFile.close()

        except IOError:
            print('File not found or cannot be opened.')
            return

        products = {}
        sales = []

        for line in records:
            line = line.rstrip('\n')
            data = line.split('|')

            if data[0] == 'P':
                productId = int(data[1])
                name = data[2]
                price = float(data[3])
                quantity = int(data[4])

                newProduct = product.Product(productId, name,
                                             price, quantity)

                products[productId] = newProduct

            elif data[0] == 'S':
                productId = int(data[1])
                quantity = int(data[2])
                amount = float(data[3])

                sale = {'productId': productId,
                        'quantity': quantity,
                        'amount': amount}

                sales.append(sale)

        self.__products = products
        self.__sales = sales

        print('Data loaded successfully.')


def saleInput(cafe):
    productId = int(input('Enter product ID: '))
    quantity = input('Enter quantity: ')

    if not quantity.isdecimal():
        print('Invalid quantity.')
        return

    quantity = int(quantity)

    result = cafe.recordSale(productId, quantity)

    print(result)


def menu():

    cafe = Cafe()

    while True:

        print("1. Register product")

        print("2. View products")

        print("3. Replenish stock")

        print("4. Record sale")

        print("5. Show summary")

        print("6. Save data")

        print("7. Load data")

        print("8. Exit")

        choice = int(input())

        if choice < 1 or choice > 8:
            print("invalid choice")

        elif choice == 1:
            product.register_product(cafe)

        elif choice == 2:
            product.view_products(cafe)

        elif choice == 3:
            product.replenish_stock(cafe)

        elif choice == 4:
            saleInput(cafe)

        elif choice == 5:
            cafe.showSummary()

        elif choice == 6:
            cafe.saveData()

        elif choice == 7:
            cafe.loadData()

        elif choice == 8:
            print("goodbye")
            break


menu()