import time

def turing_makinesi_plaka_taniyici(plaka):
    bant = list(plaka) + ['boşluk'] 
    kafa_pozisyonu = 0
    mevcut_durum = 'q0'
    
    print(f"\nGirdi: {plaka}\n")

    while mevcut_durum not in ['q_accept', 'q_red']:
    
        if kafa_pozisyonu >= len(bant):
            bant.append('boşluk')
            
        okunan = bant[kafa_pozisyonu]
        
        print(f"Durum {mevcut_durum}, okunan: {okunan}")
        
        yeni_durum = mevcut_durum
        yazilacak_sembol = okunan
        yon = 'S' 
        
        if mevcut_durum == 'q0': 
            if okunan.isdigit():
                yeni_durum, yazilacak_sembol, yon = ('q1', okunan, 'R')
            else:
                yeni_durum, yazilacak_sembol, yon = ('q_red', okunan, 'S')

        elif mevcut_durum == 'q1': 
            if okunan.isdigit():
                yeni_durum, yazilacak_sembol, yon = ('q2', okunan, 'R')
            else:
                yeni_durum, yazilacak_sembol, yon = ('q_red', okunan, 'S')

        elif mevcut_durum == 'q2': 
            if okunan.isupper() and okunan.isalpha():
                yeni_durum, yazilacak_sembol, yon = ('q3', okunan, 'R')
            else:
                yeni_durum, yazilacak_sembol, yon = ('q_red', okunan, 'S')

        elif mevcut_durum == 'q3': 
            if okunan.isupper() and okunan.isalpha():
                yeni_durum, yazilacak_sembol, yon = ('q4', okunan, 'R')
            else:
                yeni_durum, yazilacak_sembol, yon = ('q_red', okunan, 'S')

        elif mevcut_durum == 'q4': 
            if okunan.isdigit():
                yeni_durum, yazilacak_sembol, yon = ('q5', okunan, 'R')
            else:
                yeni_durum, yazilacak_sembol, yon = ('q_red', okunan, 'S')

        elif mevcut_durum == 'q5':
            if okunan.isdigit():
                yeni_durum, yazilacak_sembol, yon = ('q6', okunan, 'R')
            else:
                yeni_durum, yazilacak_sembol, yon = ('q_red', okunan, 'S')

        elif mevcut_durum == 'q6': 
            if okunan.isdigit():
                yeni_durum, yazilacak_sembol, yon = ('q7', okunan, 'R')
            else:
                yeni_durum, yazilacak_sembol, yon = ('q_red', okunan, 'S')

        elif mevcut_durum == 'q7': 
            if okunan == 'boşluk':
                yeni_durum, yazilacak_sembol, yon = ('q_accept', 'boşluk', 'S')
            else:
                yeni_durum, yazilacak_sembol, yon = ('q_red', okunan, 'S')

    
        bant[kafa_pozisyonu] = yazilacak_sembol
        
        mevcut_durum = yeni_durum
        
        if yon == 'R':
            kafa_pozisyonu += 1
        elif yon == 'L':
            kafa_pozisyonu -= 1
        
            if kafa_pozisyonu < 0: 
                kafa_pozisyonu = 0
        
        time.sleep(0.1)

    if mevcut_durum == 'q_accept':
        print("Sonuç: KABUL")
    else:
        print("Sonuç: RED")

if __name__ == "__main__":
    plaka_girdisi = input("Plaka giriniz: ")
    turing_makinesi_plaka_taniyici(plaka_girdisi)