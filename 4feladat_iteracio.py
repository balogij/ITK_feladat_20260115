mondat = str(input('Adj meg egy mondatot: '))
maganhangzo = ['a','á','e','é','i','í','o','ó','ö','ő','u','ú','ü','ű']

chars = {}
ossz_db = 0
for ch in mondat.lower():
    if(ch in maganhangzo):
        ossz_db += 1
        chars[ch] = chars.get(ch,0) + 1

if ossz_db > 0:
    print(f'A mondatban {ossz_db} magánhangzó van. Ezek:')
    for mgh, db in sorted(chars.items()):
        print(f"  {mgh}: {db} db")
else:
    print("Nem található magánhangzó a szövegben.")