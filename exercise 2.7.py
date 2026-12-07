# create a name with tab (/t) and newline (/n) spaces around it
name="\t Albert Einstein \n"
print("unstripped:")
print(name)

print("using lstrip():")
print(name.lstrip())

print("using rstrip():")
print(name.rstrip())

print("using strip():")
print(name.strip())
