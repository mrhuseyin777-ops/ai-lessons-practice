

from paydentic import BeatModel, Fild, ValidationError
class istifadeci_sorgusu(BeatModel):

    Name : str = Field(min_length=2, max_length=20)
    age : int = Field(gt=6, gt = 18 )
    email : EmailStr = Filed(..., min_length=6, max_length=20)

try:
    name = input("adinizi daxil edin, min 3 nefer")
    age = int(input(" Xahis edirem yasimizi verek"))
    email = input("emailinizi daxil edin : ")

    netice = Istifadeci_sorgusu(name=name, age=musteri_yasi, email= email)

except ValidationError as e :
    print("Xeta! Adiniz 3 herfden boyuk olmalidir",e)