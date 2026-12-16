from flask import Flask, jsonify

app = Flask(__name__) # Instance of Flask

# Endpoint
#app-decorator   http method    parameter
@app.get('/say-hi')
def function_to_say_hi():
    return jsonify("Hello cohort 72")

# Get http://127.0.0.1:5000/say-boo
@app.get('/say-boo')
def function_to_say_boo():
    return jsonify("Boo")

student_cohort_72 = ["me", "you", "they", "us", "we", "them", "ours", "his", "hers"]

# Get http://127.0.0.1:5000/students-72
@app.get("/students-72")
def get_student_names():
    return jsonify(student_cohort_72)

# ------ COUPONS -------
coupons = [
  {"_id": 1, "code": "WELCOME10", "discount": 10},
  {"_id": 2, "code": "SPOOKY25", "discount": 25},
  {"_id": 3, "code": "VIP50", "discount": 50}
]

@app.get("/api/coupons")
def get_coupons():
    return jsonify(coupons)


@app.get("/api/coupons/count")
def get_coupon_count():
    return jsonify(len(coupons))


if __name__ == "__main__":
    app.run(debug=True)  # Hot reload
