def teskari_sozlar(matn):
    sozlar = matn.split()
    teskari_soizlar = [soz[::-1] for soz in sozlar]
    return ' '.join(teskari_soizlar)

print(teskari_sozlar("Hello world"))  # "olleH dlrow"
