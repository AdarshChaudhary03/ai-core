# Project Requirements Examples

## Example 1: Simple TODO Application

A simple task management application where users can create, read, update, and delete tasks.

### Features
- User authentication (login/signup)
- Create new tasks
- View all tasks
- Mark tasks as complete
- Delete tasks
- Search tasks by keyword
- Filter tasks by status (pending, completed)

### Entities
- Users
- Tasks
- Categories

### API Endpoints
- POST /api/auth/register - Register new user
- POST /api/auth/login - Login user
- GET /api/tasks - Get all tasks
- POST /api/tasks - Create new task
- PUT /api/tasks/:id - Update task
- DELETE /api/tasks/:id - Delete task
- GET /api/tasks/search - Search tasks

---

## Example 2: E-Commerce Product Catalog

An online store where customers can browse products, add items to cart, and place orders.

### Features
- Product browsing with filters
- Shopping cart functionality
- Order placement
- Order history tracking
- Product reviews and ratings
- Inventory management
- Payment processing integration

### Entities
- Products
- Categories
- Users/Customers
- Orders
- OrderItems
- Reviews
- Cart

### API Endpoints
- GET /api/products - Get all products
- GET /api/products/:id - Get product details
- POST /api/cart - Add to cart
- GET /api/cart - Get cart contents
- POST /api/orders - Create order
- GET /api/orders - Get user orders
- POST /api/reviews - Add product review

---

## Example 3: Content Management System (CMS)

A CMS for managing blog posts, pages, and user content with publishing workflows.

### Features
- Create and edit blog posts
- User roles and permissions
- Publishing workflow (draft, pending, published)
- SEO optimization
- Comments on posts
- Tag and category management
- Media management

### Entities
- Users
- Posts
- Comments
- Tags
- Categories
- Media

### API Endpoints
- POST /api/posts - Create post
- GET /api/posts - Get all posts
- PUT /api/posts/:id - Update post
- DELETE /api/posts/:id - Delete post
- POST /api/posts/:id/comments - Add comment
- GET /api/posts/:id/comments - Get comments
- POST /api/media - Upload media
