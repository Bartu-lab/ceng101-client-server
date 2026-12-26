 CENG101 İstemci-Sunucu Toplama Uygulaması

Ad Soyad: Bartu Demirbaş
Öğrenci No:250444050

 Nasıl çalıştırılır?
Proje klasöründe  iki ayrı terminal açılır:

 Sorular
 
*** 1. bind, listen ve accept ne işe yarar?

1. bind: sunucu soketyini belirli bir IP adresine sabitler. 
Listen: Soketi pasif dinleme moduna alır ve gelen TCP bağlantı istekleri için iletişim sisteminde bir sıra oluşturur.
Accept:sıradaki bağlantıyı kabul eder ve o istemciyle özel haberleşme yapmak için yeni bir bağlantı soketi ile adres bilgisini döndürür.

*** 2. Sunucu çalışmıyorken istemci bağlanırsa ne olur?
 
 2. 127.0.0.1:5000 portunu dilneyen bir süreç yok o yüzden işletim sistemi bağlantıyı kabul etmeyebilir

*** 3. İkinci bir istemci bağlanırsa ne olur?

3. Mevcut server.py tek iş parçacıklı  ve tek seferlik accept() yapısıyla çalıştığı için İlk istemciyle işlem bitene kadar ikinci istemciye sırayla hizmet verilmez.
