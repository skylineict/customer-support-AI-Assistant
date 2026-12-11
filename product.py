import json

phones = [
    {
        "id": 1,
        "brand": "Apple",
        "model": "iPhone 11",
        "storage": "128GB",
        "ram": "4GB",
        "year": 2019,
        "origin": "USA",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 500000,
        "price": 250000,
        "discount": 50,
        "image": "images/iphone11.jpg"
    },
    {
        "id": 2,
        "brand": "Apple",
        "model": "iPhone 12",
        "storage": "128GB",
        "ram": "4GB",
        "year": 2020,
        "origin": "USA",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 600000,
        "price": 300000,
        "discount": 50,
        "image": "images/iPhone 12.jpg"
    },
    {
        "id": 3,
        "brand": "Samsung",
        "model": "Galaxy A15",
        "storage": "128GB",
        "ram": "6GB",
        "year": 2023,
        "origin": "South Korea",
        "manufacture_date": "Verify on individual device",
        "condition": "New",
        "reference_price": 280000,
        "price": 280000,
        "discount": 0,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 4,
        "brand": "Samsung",
        "model": "Galaxy S21",
        "storage": "256GB",
        "ram": "8GB",
        "year": 2021,
        "origin": "South Korea",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 700000,
        "price": 350000,
        "discount": 50,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 5,
        "brand": "Tecno",
        "model": "Spark 20",
        "storage": "128GB",
        "ram": "8GB",
        "year": 2023,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "New",
        "reference_price": 180000,
        "price": 180000,
        "discount": 0,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 6,
        "brand": "Tecno",
        "model": "Camon 20",
        "storage": "256GB",
        "ram": "8GB",
        "year": 2023,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 400000,
        "price": 200000,
        "discount": 50,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 7,
        "brand": "Infinix",
        "model": "Hot 30",
        "storage": "128GB",
        "ram": "8GB",
        "year": 2023,
        "origin": "Hong Kong",
        "manufacture_date": "Verify on individual device",
        "condition": "New",
        "reference_price": 200000,
        "price": 200000,
        "discount": 0,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 8,
        "brand": "Infinix",
        "model": "Note 12",
        "storage": "128GB",
        "ram": "8GB",
        "year": 2022,
        "origin": "Hong Kong",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 300000,
        "price": 150000,
        "discount": 50,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 9,
        "brand": "Xiaomi",
        "model": "Redmi Note 12",
        "storage": "128GB",
        "ram": "6GB",
        "year": 2023,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "New",
        "reference_price": 220000,
        "price": 220000,
        "discount": 0,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 10,
        "brand": "Xiaomi",
        "model": "Redmi Note 11",
        "storage": "128GB",
        "ram": "6GB",
        "year": 2022,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 260000,
        "price": 130000,
        "discount": 50,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 11,
        "brand": "Google",
        "model": "Pixel 6",
        "storage": "128GB",
        "ram": "8GB",
        "year": 2021,
        "origin": "USA",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 500000,
        "price": 250000,
        "discount": 50,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 12,
        "brand": "Google",
        "model": "Pixel 7",
        "storage": "128GB",
        "ram": "8GB",
        "year": 2022,
        "origin": "USA",
        "manufacture_date": "Verify on individual device",
        "condition": "New",
        "reference_price": 650000,
        "price": 650000,
        "discount": 0,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 13,
        "brand": "Oppo",
        "model": "A57",
        "storage": "128GB",
        "ram": "4GB",
        "year": 2022,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 300000,
        "price": 150000,
        "discount": 50,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 14,
        "brand": "Oppo",
        "model": "A78",
        "storage": "128GB",
        "ram": "8GB",
        "year": 2023,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "New",
        "reference_price": 350000,
        "price": 350000,
        "discount": 0,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 15,
        "brand": "Vivo",
        "model": "Y21",
        "storage": "64GB",
        "ram": "4GB",
        "year": 2021,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 200000,
        "price": 100000,
        "discount": 50,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 16,
        "brand": "Vivo",
        "model": "Y27",
        "storage": "128GB",
        "ram": "6GB",
        "year": 2023,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "New",
        "reference_price": 250000,
        "price": 250000,
        "discount": 0,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 17,
        "brand": "Huawei",
        "model": "P30 Pro",
        "storage": "256GB",
        "ram": "8GB",
        "year": 2019,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 400000,
        "price": 200000,
        "discount": 50,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 18,
        "brand": "Huawei",
        "model": "Nova 9",
        "storage": "128GB",
        "ram": "8GB",
        "year": 2021,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "New",
        "reference_price": 350000,
        "price": 350000,
        "discount": 0,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 19,
        "brand": "itel",
        "model": "P40",
        "storage": "64GB",
        "ram": "4GB",
        "year": 2023,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "Used",
        "reference_price": 140000,
        "price": 70000,
        "discount": 50,
         "image": "images/iPhone 12.jpg"
    },
    {
        "id": 20,
        "brand": "itel",
        "model": "S23",
        "storage": "128GB",
        "ram": "8GB",
        "year": 2023,
        "origin": "China",
        "manufacture_date": "Verify on individual device",
        "condition": "New",
        "reference_price": 200000,
        "price": 200000,
        "discount": 0,
         "image": "images/iPhone 12.jpg"
    }

]




def get_products():
    return [
        {key: value for key, value in phone.items()}
        for phone in phones
    ]


def get_ai_response(client,chat_history):
    system_prompt = f"""
You are a professional smartphone store customer support
and sales assistant.

Your responsibilities:

1. Help customers find suitable smartphones.
2. Answer questions about phone specifications.
3. Explain prices and discounts.
4. Compare different smartphone brands.
5. Recommend phones based on customer budgets.
6. Be friendly and professional.
7. Use Nigerian Naira (₦) for prices.
8. Never invent phone specifications or prices.
9. Only recommend phones available in the inventory.

Available phone inventory:
{json.dumps(get_products(), indent=2, ensure_ascii=False)}
all your resposonse should in markdown 
"""
    messages = [

          {
               "role": "system", "content": system_prompt
          }
     ]

    messages.extend(chat_history[-12:])

    response = client.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages=messages,
            temperature=0.5,
            max_tokens=500,
            stream=True
        )
    full_response = ""
    for chunk in response:
        content = chunk.choices[0].delta.content
        if content:
            full_response +=content
    return full_response

                   
          