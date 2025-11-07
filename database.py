from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()


class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True) 
    name = Column(String(50), nullable=False)
    email = Column(String(50), nullable=False, unique=True)
    
    orders = relationship("Order", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"

class Product(Base):
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    price = Column(Integer, nullable=False)  
    
    orders = relationship("Order", back_populates="product")
    
    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price=${self.price})>"

class Order(Base):
    __tablename__ = 'orders'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)  # user_id, not user_account_name
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    
    user = relationship("User", back_populates="orders")
    product = relationship("Product", back_populates="orders")
    
    def __repr__(self):
        return f"<Order(id={self.id}, user_id={self.user_id}, product_id={self.product_id}, quantity={self.quantity})>"


def create_sqlite_database():
    print("✅ TechMart store database system is ready!")

def setup_database():
    """Setup the store's inventory and customer management system"""
    try:
        Base.metadata.create_all(engine)
        print("✅ Store systems initialized - ready for customers!")
    except Exception as e:
        print(f"❌ Store setup error: {e}")

def get_session():
    return Session()


def insert_sample_data():
    session = get_session()
    
    try:
        
        session.query(Order).delete()
        session.query(User).delete()
        session.query(Product).delete()
        
        user1 = User(name="Alice Johnson", email="alice@email.com")
        user2 = User(name="Bob Smith", email="bob@email.com")
        
        session.add(user1)
        session.add(user2)
        session.flush() 
        
        print(f"🙋‍♀️ Welcome new customers: {user1.name} (Customer #{user1.id}) and {user2.name} (Customer #{user2.id})")
        
        # Stock our electronics inventory
        product1 = Product(name="Gaming Laptop", price=999)  
        product2 = Product(name="Wireless Mouse", price=30)
        product3 = Product(name="Mechanical Keyboard", price=75)
        
        session.add_all([product1, product2, product3])
        session.flush()  
        
        print(f"📦 Inventory stocked with hot tech items:")
        print(f"   • {product1.name} → ${product1.price}")
        print(f"   • {product2.name} → ${product2.price}")
        print(f"   • {product3.name} → ${product3.price}")
        
        # Customer purchases
        order1 = Order(user_id=user1.id, product_id=product1.id, quantity=1)  # Alice buys a Gaming Laptop
        order2 = Order(user_id=user1.id, product_id=product2.id, quantity=2)  # Alice gets 2 Wireless Mice
        order3 = Order(user_id=user2.id, product_id=product2.id, quantity=3)  # Bob orders 3 Wireless Mice for his office
        order4 = Order(user_id=user2.id, product_id=product3.id, quantity=1)  # Bob treats himself to a Mechanical Keyboard
        
        session.add_all([order1, order2, order3, order4])
        
        session.commit()
        print("🛒 Fantastic! 4 successful customer purchases recorded!")
        
    except Exception as e:
        session.rollback()
        print(f"❌ Error inserting data: {e}")
    finally:
        session.close()

def retrieve_all_users():
    session = get_session()
    
    try:
        users = session.query(User).all()
        print("\n� CUSTOMER DIRECTORY:")
        print("-" * 50)
        for user in users:
            print(f"Customer #{user.id}: {user.name} | Email: {user.email}")
        return users
    finally:
        session.close()

def retrieve_all_products():
    session = get_session()
    
    try:
        products = session.query(Product).all()
        print("\n� ELECTRONICS CATALOG:")
        print("-" * 50)
        for product in products:
            print(f"Item #{product.id}: {product.name} - ${product.price}")
        return products
    finally:
        session.close()

def retrieve_all_orders():
    session = get_session()
    
    try:
        orders = session.query(Order).join(User).join(Product).all()
        print("\n🧾 SALES TRANSACTIONS:")
        print("-" * 80)
        for order in orders:
            print(f"📱 {order.user.name} purchased {order.quantity}x {order.product.name}")
        return orders
    finally:
        session.close()

def update_product_price(product_id, new_price):
    session = get_session()
    
    try:
        product = session.query(Product).filter(Product.id == product_id).first()
        if product:
            old_price = product.price
            product.price = new_price
            session.commit()
            print(f"🏷️ PRICE UPDATE: {product.name} marked down from ${old_price} to ${new_price}!")
            return product
        else:
            print(f"❌ Sorry, item #{product_id} not found in our catalog")
            return None
    except Exception as e:
        session.rollback()
        print(f"❌ Pricing system error: {e}")
    finally:
        session.close()

def delete_user_by_id(user_id):
    session = get_session()
    
    try:
        user = session.query(User).filter(User.id == user_id).first()
        if user:
            user_name = user.name
            session.delete(user)  
            session.commit()
            print(f"👋 Customer {user_name} (#{user_id}) has closed their account. We'll miss you!")
            return True
        else:
            print(f"❌ Customer #{user_id} not found in our system")
            return False
    except Exception as e:
        session.rollback()
        print(f"❌ Account closure error: {e}")
        return False
    finally:
        session.close()

# Welcome to TechMart Electronics Store!
def run_electronics_store():
    """Experience a day at TechMart Electronics Store!"""
    print("🏪 WELCOME TO TECHMART ELECTRONICS STORE!")
    print("=" * 60)
    print("Your one-stop shop for all things tech! 💻📱🖱️")
    
    # Setting up the store
    print("\n🔧 OPENING THE STORE...")
    print("Setting up our inventory system...")
    create_sqlite_database()
    setup_database()
    
    # Stocking the store and registering customers
    print("\n� STOCKING INVENTORY & REGISTERING CUSTOMERS...")
    insert_sample_data()
    
    # Store operations
    print("\n�️ STORE IS NOW OPEN FOR BUSINESS!")
    
    print("\n👥 Our Valued Customers:")
    retrieve_all_users()
    
    print("\n💻 Today's Featured Electronics:")
    retrieve_all_products()
    
    print("\n🧾 Recent Customer Purchases:")
    retrieve_all_orders()
    
    print("\n💰 FLASH SALE! Price Drop Alert!")
    print("📢 Special promotion: Wireless Mouse now on sale!")
    update_product_price(2, 25)  # Mouse price drop from $30 to $25
    
    print("\n🏷️ Updated Store Prices:")
    retrieve_all_products()
    
    print("\n😔 Customer Account Closure...")
    print("Alice has decided to close her account and requested data deletion...")
    delete_user_by_id(1)  # Alice closes account
    
    print("\n� End of Day Report:")
    print("Remaining customers and their purchase history:")
    retrieve_all_users()
    retrieve_all_orders()
    
    print("\n🎉 STORE CLOSING - THANK YOU FOR SHOPPING WITH TECHMART!")
    print(f"📁 All transactions saved in: shop.db")
    print("💝 Come back tomorrow for more amazing tech deals!")
    
if __name__ == "__main__":
    run_electronics_store()
