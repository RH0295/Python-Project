class food():
    def __init__(self, food_name, vegan = None): # = "none" new 
        self.name = food_name
        self.vegan = vegan if vegan else[] # need to learn the proper usage of this, probably confusing due to naming

    def listing(self):
        print('Heres a list of food we have:')
        for list in self.name:
            print(list.title())
        print('Suitable for vegans:')
        for listing_v in self.vegan: # v = vegan
            print(listing_v.title())


class customer():
    def __init__(self, c_name): # c = customer
        self.name = c_name
        self.order_list = []
    
    def order(self, food_obj, food_item): #food_obj random name it needs to read
        if food_item in food_obj.name or food_item in food_obj.vegan:      
            self.order_list.append(food_item)
            print(f'{self.name.title()} ordered {food_item.title()}')
        else:
            print(f"Sorry, {food_item.title()} is not available.")

    def show_order(self):
        # Print all items in the customer's order
        print(f'{self.name.title()}\'s order:')
        for item in self.order_list:
            print(f'{item.title()}')
        #else:
           # print("No items in the order.")

        

# a = all 
a_food = food(
    food_name = ['pasta', 'cheese & ham crossiant','cookie', 'pizza'],
    vegan = ['salad', 'fruit']
)
#Listing food
a_food.listing()


#customer interaction beginning loop
while True:
    customer_name = input('Name: ')
    customer1 = customer (c_name = customer_name)
    
    #food ordering
    while True:
        food_order = input(f'What food would you like?: ')
        if food_order in a_food.name + a_food.vegan:
            customer1.order(a_food, food_order)
            
            #loop during yes/no
            while True:
                optional = input(f'Would like to anything else? "yes/no": ')
                if optional == 'yes':
                    
                    #loop during what else
                    while True:
                        add_more = input(f'What else would you like to add? ("exit" to back out): ')
                        if add_more in a_food.name + a_food.vegan:
                            customer1.order(a_food, add_more)
                            print(f'adding {add_more}')
                        elif add_more == 'exit':
                            break # back to "Would like to anything else?"
                        else:
                            print(f'{add_more} is invalid.')


                elif optional =='no':
                    customer1.show_order()
                    break # back to food_order input
                else:
                    print(f'Invalid command')
                    
            break # back to "name" input
        else:
            print(f'Invalid food')

