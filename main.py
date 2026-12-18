from flask import Flask, jsonify, request #import Flask class and jsonify function

app = Flask(__name__) # Instance of Flask

# Endpoint
#app-decorator   http method    path parameter/route
@app.get('/say-hi') # decorator to define the route and HTTP method
def function_to_say_hi(): # Handler function
    return jsonify("Hello cohort 72") # return response as JSON

# Get http://127.0.0.1:5000/say-boo
@app.get('/say-boo')
def function_to_say_boo():
    return jsonify("Boo")

student_cohort_72 = ["me", "you", "they", "us", "we", "them", "ours", "his", "hers"]

# Get http://127.0.0.1:5000/students-72
@app.get("/students-72")
def get_student_names():
    return jsonify(student_cohort_72)

# Path parameter example
# Get http://127.0.0.1:5000/greet/<name>
@app.get("/greet/<string:student_name>")
def say_hi_to_student(student_name):
    return jsonify(f"Hello {student_name} from cohort 72")


# GET http://127.0.0.1:5000/cohorts/<72>
@app.get("/cohorts/<int:cohort_number>") # <int:cohort_number> is a path parameter of type integer
def get_cohort_number(cohort_number):
    return jsonify({"cohort_number": cohort_number}) # using a dictionary to return JSON object with key-value pair

products = [
    {
        "_id": 1,
        "name": "Nintendo Switch",
        "price": 499.99
    },
    {
        "_id": 2,
        "name": "Smart Refrigerator",
        "price": 999.99
    },
    {
        "_id": 3,
        "name": "Bluetooth Speaker",
        "price": 79.99
    }
]

# Get http://127.0.0.1:5000/api/products
@app.get("/api/products")
def get_products():
    return jsonify(products)



# GET http://127.0.0.1:5000/api/products/<2>
@app.get("/api/products/<int:product_id>")
def get_product_by_id(product_id):
    #logic to find product by id
    for product in products:
        print(product["_id"])
        if product["_id"] == product_id:
            return jsonify({
                "data": product
            })

    return jsonify({"message": "Product not found"}), 404 # return 404 status code if product not found



# POST http://127.0.0.1:5000/api/products -> Create a new product
@app.post("/api/products")
def create_product():
    new_product = request.get_json() # Get the JSON data from the request body
    print(new_product)

    new_product["_id"] = products[-1]["_id"]+1 # len(products) + 1 # Assign a new id to the product

    products.append(new_product) # Add the new product to the products list

    return jsonify({
        "message": "Product created successfully"
    }), 201 # CREATED return 201 status code for resource created



# PUT http://127.0.0.1:5000/api/products/<2> -> Update a product
@app.put("/api/products/<int:product_id>")
def update_product_by_id(product_id):

    #logic here
    updated_product = request.get_json() # Get the JSON data from the request body
    for product in products:
        if product["_id"] == product_id:
            # update the product with the new data
            product["name"] = updated_product["name"]
            product["price"] = updated_product["price"]
            return jsonify({
                "message": "Product updated successfully",
                "data": product
            }), 200 # OK

    return jsonify({"message": "Product not found"}), 404 # NOT FOUND

# DELETE http://127.0.0.1:5000/api/products/<2> -> Delete a product
@app.delete("/api/products/<int:product_id>")
def delete_product_by_id(product_id):
    for product in products:
        if product["_id"] == product_id:
            products.remove(product)
            return "", 204

    return jsonify({"message": "Product not found"}), 404











# ------ COUPONS -------
coupons = [
  {"_id": 1, "code": "WELCOME10", "discount": 10},
  {"_id": 2, "code": "SPOOKY25", "discount": 25},
  {"_id": 3, "code": "VIP50", "discount": 50}
]

# GET http://127.0.0.1:5000/api/coupons
@app.get("/api/coupons")
def get_coupons():
    return jsonify(coupons)


@app.get("/api/coupons/count")
def get_coupon_count():
    return jsonify(len(coupons))


@app.post("/api/coupons")
def create_coupon():
    new_coupon = request.get_json()
    new_coupon["_id"] = coupons[-1]["_id"] + 1 # can also use len(coupons) + 1
    coupons.append(new_coupon)

    return jsonify(new_coupon), 201


@app.get("/api/coupons/<int:_id>")
def get_coupon_by_id(_id):
    for coupon in coupons:
        if coupon["_id"] == _id:
            return jsonify(coupon)

    return jsonify({"message": "Coupon not found"}), 404


# PUT http://127.0.0.1:5000/api/coupons/2 -> Update a coupon
@app.put("/api/coupons/<int:coupon_id>")
def update_coupon_by_id(coupon_id):
    updated_coupon = request.get_json()
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            coupon["code"] = updated_coupon["code"]
            coupon["discount"] = updated_coupon["discount"]
            return jsonify({
                "message": "Coupon updated successfully",
                "data": coupon
            }), 200

    return jsonify({"message": "Coupon not found"}), 404


# DELETE http://127.0.0.1:5000/api/coupons/2 -> Delete a coupon
@app.delete("/api/coupons/<int:coupon_id>")
def delete_coupon_by_id(coupon_id):
    for coupon in coupons:
        if coupon["_id"] == coupon_id:
            coupons.remove(coupon)
            return jsonify({"message": "Coupon deleted successfully"}), 200

    return jsonify({"message": "Coupon not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)  # Hot reload
