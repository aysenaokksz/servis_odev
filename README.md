# RectangleArea Servisi

ROS 2 Humble ile dikdörtgen alanı hesaplama ödevi.
`alan_interfaces` servis tanımını, `alan_py` sunucu ve istemciyi içerir.
İstek alanları `width` ve `height`, yanıt alanları `area` ve `success` olur.

## Kurulum

```bash
source /opt/ros/humble/setup.bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/aysenaokksz/servis_odev.git
cd ~/ros2_ws
colcon build --packages-select alan_interfaces alan_py
```

## Çalıştırma

Terminal 1 — sunucu:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run alan_py alan_server
```

Terminal 2 — istemci ve doğrudan servis çağrısı:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run alan_py alan_client 4 5
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: 4.0, height: 5.0}"
```

İstemci çıktısındaki sonuç:

```text
4.0 x 5.0 = 20.0 | success=True
```

Servis çağrısının yanıtı:

```text
alan_interfaces.srv.RectangleArea_Response(area=20.0, success=True)
```

## Bonus

Negatif kenarlar sunucuda reddedilir; `area=0.0`, `success=False` döner.

```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: -2.0, height: 5.0}"
```

Yanıt:

```text
alan_interfaces.srv.RectangleArea_Response(area=0.0, success=False)
```

Sunucuyu durdurmak için Terminal 1'de `Ctrl+C` kullanılır.

## Terminal ekran görüntüsü

![Alan hesabı ve negatif kenar kontrolü](images/terminal.png)
