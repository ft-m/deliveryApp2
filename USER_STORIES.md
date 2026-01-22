# User Stories - Food Delivery Application

## 🎯 Product Backlog

### Epic 1: User Management & Authentication

#### US-1.1: Customer Registration
**As a** customer  
**I want to** register with my personal information  
**So that** I can order food for delivery  

**Acceptance Criteria:**
- Username, email, password required
- Address and phone number collected
- Doorbell info optional
- Password confirmation validation
- Unique email/username validation
- JWT tokens returned on successful registration

**Priority:** High  
**Story Points:** 3

---

#### US-1.2: Restaurant Registration
**As a** restaurant owner  
**I want to** register my restaurant  
**So that** I can receive and manage orders  

**Acceptance Criteria:**
- Restaurant name, location required
- Contact email and phone collected
- Account created with RESTAURANT role
- Can login immediately after registration

**Priority:** High  
**Story Points:** 3

---

#### US-1.3: DeliveryMan Registration
**As a** delivery person  
**I want to** register as a delivery man  
**So that** I can accept delivery jobs  

**Acceptance Criteria:**
- Username, email, password required
- Vehicle type optional
- Status defaults to AVAILABLE
- Account created with DELIVERYMAN role

**Priority:** High  
**Story Points:** 2

---

#### US-1.4: User Login
**As a** user (any role)  
**I want to** login with my credentials  
**So that** I can access my account  

**Acceptance Criteria:**
- Login with username/email + password
- JWT access and refresh tokens returned
- Redirected to role-specific dashboard
- Error message on invalid credentials

**Priority:** High  
**Story Points:** 2

---

#### US-1.5: User Logout
**As a** logged-in user  
**I want to** logout from my account  
**So that** my session is terminated securely  

**Acceptance Criteria:**
- Tokens removed from storage
- Redirected to login page
- Cannot access protected routes after logout

**Priority:** Medium  
**Story Points:** 1

---

### Epic 2: Restaurant & Menu Management

#### US-2.1: Browse Restaurants
**As a** customer  
**I want to** see a list of available restaurants  
**So that** I can choose where to order from  

**Acceptance Criteria:**
- View all active restaurants
- See restaurant name, location
- See average rating and review count
- Click to view restaurant menu

**Priority:** High  
**Story Points:** 3

---

#### US-2.2: View Restaurant Menu
**As a** customer  
**I want to** view a restaurant's menu with prices  
**So that** I can decide what to order  

**Acceptance Criteria:**
- See all available products
- Product name, description, price shown
- Only available items displayed
- Products grouped by category (optional)

**Priority:** High  
**Story Points:** 2

---

#### US-2.3: Add Menu Item
**As a** restaurant owner  
**I want to** add new items to my menu  
**So that** customers can order them  

**Acceptance Criteria:**
- Provide name, description, price
- Select category (optional)
- Set availability status
- Item appears in menu immediately

**Priority:** High  
**Story Points:** 3

---

#### US-2.4: Edit Menu Item
**As a** restaurant owner  
**I want to** update my menu items  
**So that** I can change prices or descriptions  

**Acceptance Criteria:**
- Edit name, description, price
- Change availability status
- Changes reflected immediately
- Cannot edit other restaurants' items

**Priority:** Medium  
**Story Points:** 2

---

#### US-2.5: Remove Menu Item
**As a** restaurant owner  
**I want to** remove items from my menu  
**So that** customers cannot order discontinued items  

**Acceptance Criteria:**
- Delete product permanently
- Confirmation before deletion
- Item removed from menu
- Past orders still reference the item

**Priority:** Medium  
**Story Points:** 2

---

#### US-2.6: Toggle Product Availability
**As a** restaurant owner  
**I want to** mark items as available/unavailable  
**So that** I can handle stock shortages  

**Acceptance Criteria:**
- Toggle availability with one click
- Unavailable items hidden from customers
- Can re-enable anytime
- Status change immediate

**Priority:** High  
**Story Points:** 2

---

### Epic 3: Order Management

#### US-3.1: Create Order
**As a** customer  
**I want to** place an order from a restaurant  
**So that** I can have food delivered  

**Acceptance Criteria:**
- Select restaurant
- Add multiple items with quantities
- Provide delivery address
- Optional special instructions per item
- Optional tip amount
- See total cost (subtotal + delivery fee + tip)
- Order created with PENDING status

**Priority:** Critical  
**Story Points:** 8

---

#### US-3.2: View My Orders
**As a** customer  
**I want to** see my order history  
**So that** I can track current and past orders  

**Acceptance Criteria:**
- List all my orders
- See order status, restaurant, total
- Most recent orders first
- Click to view order details

**Priority:** High  
**Story Points:** 3

---

#### US-3.3: Track Order Status
**As a** customer  
**I want to** see the current status of my order  
**So that** I know when to expect delivery  

**Acceptance Criteria:**
- View order status (PENDING, ACCEPTED, PREPARING, READY, PICKED_UP, DELIVERED)
- See timestamps for key events
- Real-time updates (refresh to see changes)

**Priority:** High  
**Story Points:** 3

---

#### US-3.4: View Restaurant Orders
**As a** restaurant owner  
**I want to** see incoming orders  
**So that** I can prepare them  

**Acceptance Criteria:**
- View all orders for my restaurant
- Filter by status (PENDING, ACCEPTED, etc.)
- See customer name, items, total
- Orders sorted by creation time

**Priority:** High  
**Story Points:** 3

---

#### US-3.5: Accept Order
**As a** restaurant owner  
**I want to** accept a pending order  
**So that** I can start preparing it  

**Acceptance Criteria:**
- Accept button on PENDING orders
- Status changes to ACCEPTED
- Timestamp recorded
- Customer notified (future: notifications)

**Priority:** Critical  
**Story Points:** 2

---

#### US-3.6: Decline Order
**As a** restaurant owner  
**I want to** decline an order  
**So that** I can reject orders I cannot fulfill  

**Acceptance Criteria:**
- Decline button on PENDING orders
- Status changes to DECLINED
- Customer notified (future)
- Order cannot be accepted after declined

**Priority:** High  
**Story Points:** 2

---

#### US-3.7: Update Order Status
**As a** restaurant owner  
**I want to** update order preparation status  
**So that** customers and delivery men know when it's ready  

**Acceptance Criteria:**
- Progress order: ACCEPTED → PREPARING → READY
- Cannot skip states
- Timestamp for each transition
- READY status signals delivery men

**Priority:** High  
**Story Points:** 3

---

### Epic 4: Delivery Management

#### US-4.1: View Available Deliveries
**As a** delivery man  
**I want to** see orders ready for pickup  
**So that** I can choose which ones to deliver  

**Acceptance Criteria:**
- List orders with status READY
- No delivery man assigned yet
- See restaurant name, address, total
- See delivery address

**Priority:** High  
**Story Points:** 3

---

#### US-4.2: Accept Delivery
**As a** delivery man  
**I want to** accept a delivery order  
**So that** I can pick it up and deliver it  

**Acceptance Criteria:**
- Accept button on available orders
- Order assigned to me
- Status changes to PICKED_UP
- My status changes to BUSY
- Order removed from available list

**Priority:** Critical  
**Story Points:** 3

---

#### US-4.3: View My Deliveries
**As a** delivery man  
**I want to** see my active deliveries  
**So that** I can manage my workload  

**Acceptance Criteria:**
- List all orders assigned to me
- See delivery address and instructions
- See customer contact info
- Filter by status

**Priority:** High  
**Story Points:** 2

---

#### US-4.4: Complete Delivery
**As a** delivery man  
**I want to** mark a delivery as completed  
**So that** I can get paid and accept new deliveries  

**Acceptance Criteria:**
- Complete button on PICKED_UP orders
- Status changes to DELIVERED
- Timestamp recorded
- My status returns to AVAILABLE
- Can accept new deliveries

**Priority:** Critical  
**Story Points:** 2

---

### Epic 5: Payment Management

#### US-5.1: Add Payment Method
**As a** customer  
**I want to** save my payment card  
**So that** I can pay quickly for orders  

**Acceptance Criteria:**
- Enter card number (last 4 digits stored)
- Select card brand (Visa, Mastercard, etc.)
- Option to set as default
- Multiple cards supported
- Cash on delivery option available

**Priority:** Medium  
**Story Points:** 5

---

#### US-5.2: Select Payment Method
**As a** customer  
**I want to** choose how to pay  
**So that** I can use my preferred payment option  

**Acceptance Criteria:**
- Choose from saved payment methods
- Option for cash on delivery
- Default method pre-selected
- Can add new method during checkout

**Priority:** Medium  
**Story Points:** 3

---

#### US-5.3: Process Payment
**As a** customer  
**I want to** pay for my order  
**So that** the restaurant can start preparing it  

**Acceptance Criteria:**
- Payment created with order
- Card payments marked COMPLETED (simulated)
- Cash payments marked PENDING
- Transaction ID generated
- Payment amount matches order total

**Priority:** High  
**Story Points:** 5

---

#### US-5.4: Add Tip
**As a** customer  
**I want to** add a tip to my order  
**So that** I can reward good service  

**Acceptance Criteria:**
- Optional tip amount field
- Tip added to order total
- Default tip is 0
- Tip goes to delivery man (implied)

**Priority:** Low  
**Story Points:** 2

---

### Epic 6: Reviews & Ratings

#### US-6.1: Rate Restaurant
**As a** customer  
**I want to** rate a restaurant after ordering  
**So that** I can share my experience  

**Acceptance Criteria:**
- Rating 1-5 stars
- Must have ordered from restaurant
- Optional comment
- Link to specific order
- One review per order

**Priority:** Medium  
**Story Points:** 3

---

#### US-6.2: View Reviews
**As a** customer  
**I want to** read reviews of a restaurant  
**So that** I can make informed decisions  

**Acceptance Criteria:**
- See all reviews for restaurant
- View rating, comment, date
- See customer username
- Reviews sorted by date (newest first)

**Priority:** Medium  
**Story Points:** 2

---

#### US-6.3: Reply to Review
**As a** restaurant owner  
**I want to** respond to customer reviews  
**So that** I can address feedback  

**Acceptance Criteria:**
- Reply to reviews of my restaurant
- Reply shown with review
- One reply per review
- Can edit reply

**Priority:** Low  
**Story Points:** 2

---

### Epic 7: Customer Support

#### US-7.1: Create Support Ticket
**As a** customer  
**I want to** contact support  
**So that** I can get help with issues  

**Acceptance Criteria:**
- Provide subject and description
- Optionally link to an order
- Ticket created with OPEN status
- Ticket number assigned

**Priority:** Medium  
**Story Points:** 3

---

#### US-7.2: View My Tickets
**As a** customer  
**I want to** see my support tickets  
**So that** I can track my issues  

**Acceptance Criteria:**
- List all my tickets
- See subject, status, date
- Click to view details
- See all messages in ticket

**Priority:** Medium  
**Story Points:** 2

---

#### US-7.3: Add Message to Ticket
**As a** customer or admin  
**I want to** reply to a support ticket  
**So that** I can communicate about the issue  

**Acceptance Criteria:**
- Add messages to ticket thread
- See who sent each message
- Timestamps on messages
- Ticket status updates if resolved/closed

**Priority:** Medium  
**Story Points:** 3

---

#### US-7.4: Manage Support Tickets (Admin)
**As an** admin  
**I want to** view and manage all support tickets  
**So that** I can help customers  

**Acceptance Criteria:**
- View all tickets
- Filter by status (OPEN, IN_PROGRESS, RESOLVED, CLOSED)
- Assign tickets to myself
- Update ticket status
- Reply to customers

**Priority:** Medium  
**Story Points:** 5

---

#### US-7.5: Communicate with Restaurant (Admin)
**As an** admin  
**I want to** contact restaurants about issues  
**So that** I can resolve order problems  

**Acceptance Criteria:**
- See restaurant contact info
- Can email/call restaurant
- Note actions in ticket
- Coordinate between customer and restaurant

**Priority:** Low  
**Story Points:** 3 (Future implementation)

---

## 📊 Sprint Planning

### Sprint 1 (15 days): Foundation
- US-1.1, US-1.2, US-1.3, US-1.4, US-1.5 (Authentication)
- US-2.1, US-2.2 (Browse & View)

### Sprint 2 (15 days): Core Features
- US-2.3, US-2.4, US-2.6 (Menu Management)
- US-3.1, US-3.2, US-3.3 (Customer Orders)

### Sprint 3 (15 days): Restaurant & Delivery
- US-3.4, US-3.5, US-3.6, US-3.7 (Restaurant Orders)
- US-4.1, US-4.2, US-4.3, US-4.4 (Delivery)

### Sprint 4 (15 days): Payments & Reviews
- US-5.1, US-5.2, US-5.3, US-5.4 (Payments)
- US-6.1, US-6.2, US-6.3 (Reviews)

### Sprint 5 (15 days): Support & Polish
- US-7.1, US-7.2, US-7.3, US-7.4 (Support)
- Bug fixes, testing, documentation

---

## 📈 Definition of Done

A user story is considered **DONE** when:
1. ✅ Code implemented and pushed to repository
2. ✅ API endpoints working and tested
3. ✅ Frontend UI implemented
4. ✅ Manual testing completed
5. ✅ Code reviewed by team member
6. ✅ Documentation updated
7. ✅ Acceptance criteria met
8. ✅ No critical bugs

---

## 🎯 Priority Legend

- **Critical**: Core functionality, project cannot work without it
- **High**: Important features, needed for MVP
- **Medium**: Enhances user experience, nice to have
- **Low**: Future improvements, not essential for MVP
