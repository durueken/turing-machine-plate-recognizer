# Turing Makinesi ile Plaka Tanıma Simülatörü

Bu projede, Hesaplama Teorisi dersi ödevi için modern plaka tanıma sistemlerinin temel mantığını Python üzerinde bir Turing Makinesi simülatörü olarak tasarladım. Kod, kullanıcıdan aldığı plaka girdisini banta yerleştirip sonuna 'boşluk' ekleyerek çalışıyor. 

Süreç `q0` durumundan başlayıp `q7`'ye kadar gidiyor: İlk iki hanenin rakam (`q0, q1`), sonraki iki hanenin büyük harf (`q2, q3`) ve son üç hanenin tekrar rakam (`q4, q5, q6`) olduğunu durum geçişleriyle tek tek kontrol ediyor. `q7` durumunda bandın sonundaki 'boşluk' karakterini görünce işlem başarıyla tamamlanıyor ve `q_accept` durumuna geçip plakayı onaylıyor. Eğer herhangi bir adımda formata uymayan geçersiz bir karakter veya yanlış bir uzunluk gelirse, makine doğrudan `q_red` durumuna geçip girdiyi reddediyor. Kodun her adımdaki kafa hareketleri ve durum geçişleri terminalde anlık olarak izlenebiliyor.
