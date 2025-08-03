import pandas as pd
print(pd.__version__)

# to create a new vertual environment 
#  create a folder eg:- python-venv
# then open with terminal 
# type ---> python -m venv __file_name__
# to activate vertual environment in termial window shell --->
#.\myenv\Scripts\activate.ps1
# to deactivate the virtual environment
#deactivate

# myenv is the copy of python in my computer
#abb issma ek version dal sakta hu kisi pakage ka , ek version dal sakta hu kisi aur dusra package ka
#by this method we can make 10 alag alag python(aur alalag environment) ek computer ma
# if u forget about this again watch DAY43 video


# to know the package install in the vertual environment ma or in ur computer type "pip freeze" in terminal

# to import this as text ---> pip freeze > __file_naame_.txt
# 2nd step ---> pip freeze > -r __file_naame_.txt