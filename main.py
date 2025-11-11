print("halo semua yang ada di dunia ini ! ")

print("Selamat datang di program Python pertama saya.")
print("Semoga hari Anda menyenangkan!")
print("Terima kasih telah menggunakan program ini.")
print("Sampai jumpa lagi di program berikutnya!")

j =0 
if j < 5:
    print("Nilai j kurang dari 5")  
else:
    print("Nilai j 5 atau lebih")

for i in range(3):
    print("Ini adalah iterasi ke-", i)
def greet(name):
    return "Halo, " + name + "!"
print(greet("Dunia"))

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)   
print("Faktorial dari 5 adalah:", factorial(5))

print("Program selesai.")


