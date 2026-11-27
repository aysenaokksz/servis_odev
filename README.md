# RectangleArea Servisi — Ödev 3

ROS 2 Humble üzerinde dikdörtgen alanını hesaplayan özel servis.
`alan_interfaces` servis tanımını, `alan_py` Python sunucu ve istemcisini içerir.

## Servis arayüzü

`alan_interfaces/srv/RectangleArea.srv`:

```text
float64 width
float64 height
---
float64 area
bool success
```

Servis adı `/rectangle_area` olur. Sunucu `area = width * height` hesaplar.
Bonus: Kenarlardan biri negatifse sunucu `area=0.0, success=False` döndürür.
Sıfır kabul edilir. Sonlu olmayan sayılar ve taşan sonuçlar da reddedilir.

## Kurulum ve derleme

Ubuntu 22.04, ROS 2 Humble ve colcon kurulu olmalıdır.

```bash
source /opt/ros/humble/setup.bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/aysenaokksz/servis_odev.git
cd ~/ros2_ws
colcon build --packages-select alan_interfaces alan_py
```

## Çalıştırma

Terminal 1 — sunucu (açık kalsın):

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run alan_py alan_server
```

Terminal 2 — komut satırından iki kenar alan istemci:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run alan_py alan_client 4 5
```

Çıktıdaki sonuç:

```text
[rectangle_area_client]: 4.0 x 5.0 = 20.0 | success=True
```

Ondalıklı değer örneği: `ros2 run alan_py alan_client 2.5 4` → `10.0`.
Negatif değer örneği: `ros2 run alan_py alan_client -2 5` → `success=False`.
İstemci reddedilen istekte çıkış kodu 1, geçersiz komut satırı girdisinde 2 döndürür.
Sunucu yoksa istemci 10 saniye bekleyip anlaşılır bir hata verir.

## ros2 service call ile doğrulama

Sunucu açıkken, ortamı yüklenmiş Terminal 2'de:

```bash
ros2 interface show alan_interfaces/srv/RectangleArea
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: 4.0, height: 5.0}"
```

Gerçek çağrının yanıtı:

```text
response:
alan_interfaces.srv.RectangleArea_Response(area=20.0, success=True)
```

Bonus doğrulaması:

```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: -2.0, height: 5.0}"
```

```text
response:
alan_interfaces.srv.RectangleArea_Response(area=0.0, success=False)
```

Negatif değer kontrolü sunucudadır; doğrudan servis çağrısıyla da atlanamaz.
İş bitince Terminal 1'de `Ctrl+C` ile sunucuyu durdurun.

## Terminal ekran görüntüsü

![İstemci, doğrudan servis çağrısı ve negatif kenar kontrolü](images/terminal.png)

## Kontrol edilen durumlar

İki paket başarıyla derlendi. Gerçek ROS 2 servis çağrılarıyla tam sayı, ondalık,
sıfır, negatif genişlik, negatif yükseklik, iki negatif kenar, sonlu olmayan
değerler ve sayısal taşma kontrol edildi. Komut satırı istemcisi ve
`ros2 service call` ile olumlu/olumsuz yanıtlar doğrulandı.

## Kaynaklar

- [ROS 2 Humble — özel msg/srv oluşturma](https://docs.ros.org/en/humble/Tutorials/Beginner-Client-Libraries/Custom-ROS2-Interfaces.html)
- [ROS 2 Humble — Python servis ve istemci](https://docs.ros.org/en/humble/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Service-And-Client.html)

Lisans: Apache-2.0.
