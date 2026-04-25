# Wheelluck Widget Task

## Proje Açıklaması
Bu projede SaaS mantığında çalışan bir widget sistemi geliştirdim.

## Yaptıklarım
- Django backend üzerinde JavaScript döndüren bir endpoint oluşturdum (`/promotion/widget.js`)
- Bu script sayfaya eklendiğinde popup widget oluşturuyor
- Widget dış bir sayfaya `<script>` ile entegre edildi
- `/test/` route'u ile entegrasyonu simüle ettim

## Nasıl Çalışır
Sayfaya şu script eklendiğinde:

<script src="http://127.0.0.1:8000/promotion/widget.js"></script>

otomatik olarak popup açılır ve kullanıcıya ödül gösterilir.

## Not
Geliştirme sürecinde AI araçlarından destek aldım ancak özellikle widget mantığını, routing ve entegrasyon sürecini anlamaya odaklandım.
