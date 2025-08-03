# format method old way
letter = " Hey my name is {1} and I am from {0}"
country = "India"
name = "RKM"
print(letter.format(country,name))
#f-strings
print(f" Hey my name is {name} and I am from {country}")
price  = 49.99012610
txt = f"For only {price:.2f} dollars!"
print(txt)
print(f"{2*30}")
print(type(f"{2*36}"))
print(f" Hey my name is {{name}} and I am from {{country}}")