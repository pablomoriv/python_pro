# Corporate Email Generator 📧

A Python script that automates the creation of normalized corporate email addresses from raw user input by cleaning whitespace, standardizing casing, and applying custom domain formatting.

## ⚙️ How It Works

1. Collects the user's **full name**, **company name**, and **domain extension** (e.g., `.com`, `.com.mx`).
2. Normalizes the full name by stripping leading/trailing spaces, converting to lowercase, and replacing spaces with dots (`.`).
3. Cleans and formats the company name into a valid domain string.
4. Assembles and outputs the final corporate email address.

## 💻 Example Usage

```text
*** Corporate Email Generator ***
Full Name:  Pablo Moreno Rivas 
Company Name:  Global Tech 
Domain Extension: .com

Generated Corporate Email:
pablo.moreno.rivas@globaltech.com