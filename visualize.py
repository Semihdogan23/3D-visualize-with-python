import os
os.environ["XDG_SESSION_TYPE"] = "x11"
os.environ["GDK_BACKEND"] = "x11"


import pandas as pd 
import numpy as np
import open3d as o3d

print("Veri yükleniyor,lütfen bekleyin..")

#txt deki düzensiz boşluklar dikkate alınarak okunuyor 

df=pd.read_csv('Mymatrix1.txt',sep=r'\s+',header=None,names=['x','y','z','r','g','b'])

print('Veri Başarıyla yüklendi')
print(f"Toplam satır ve sütun sayısı: {df.shape}")
print("\nilk 5 satırın görünümü:")
print(df.head())

# 2.Kordinatları ve renkleri numpy arrayıne çeviriyoruz 
# Renkleri 255'e bölerek 0.0 - 1.0 arasında normalize ediyoruz.

noktalar = df[['x','y','z']].values
renkler = df[['r','g','b']].values /255.0

#3. Boş open3d nokta bulutu nesnesi oluşturuyoruz
nokta_bulutu =o3d.geometry.PointCloud()

# Nesne oluşuturmayı Vector3dVector ile yapıyoruz.
#4. Verileri nesne içine yükleme
nokta_bulutu.points = o3d.utility.Vector3dVector(noktalar)
nokta_bulutu.colors = o3d.utility.Vector3dVector(renkler)

print("Open3D nokta bulutu nesnesi başarıyla oluşturuldu.!")

#5 Nokta bulutunu ekranda interaktif bir pencere açıyoruz.
print("3D görselleştirme penceresi açılıyor...")
o3d.visualization.draw_geometries([nokta_bulutu],window_name="Mymatrix1 -3D Nokta Bulutu",width=1024,height=768)











