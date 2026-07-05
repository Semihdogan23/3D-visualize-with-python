import os
os.environ["XDG_SESSION_TYPE"] = "x11"
os.environ["GDK_BACKEND"] = "x11"


import pandas as pd 
import numpy as np
import open3d as o3d

def create_point_cloud(file_path):
    """ 
    Belirilen Txt dosyasını okur, normalize eder ve Open3d Nokta Bulutu nesnesi olarak döndürür
    """
    print(f"-->{file_path} okunuyor ve işleniyor..")


    #txt deki düzensiz boşluklar dikkate alınarak veriyi pandas ile ram'e alıyouruz."


    df=pd.read_csv(file_path,sep=r'\s+',header=None,names=['x','y','z','r','g','b'])

    # 2.Kordinatları ve renkleri numpy arrayıne çeviriyoruz 
    # Renkleri 255'e bölerek 0.0 - 1.0 arasında normalize ediyoruz.

    noktalar = df[['x','y','z']].values
    renkler = df[['r','g','b']].values /255.0

    #3. Boş open3d nokta bulutu nesnesi oluşturuyoruz
    pcd = o3d.geometry.PointCloud()

    # Nesne oluşuturmayı Vector3dVector ile yapıyoruz.
    #4. Verileri nesne içine yükleme
    pcd.points = o3d.utility.Vector3dVector(noktalar)
    pcd.colors = o3d.utility.Vector3dVector(renkler)

    return pcd

    
dosya_listesi = ['Mymatrix1.txt','Mymatrix2.txt','Mymatrix3.txt']

tum_nokta_bulutları = []

kaydirma_miktarı = 1500

print("öteleme testi başlıyor")


for i, dosya in enumerate(dosya_listesi):
    bulut_nesnesi = create_point_cloud(dosya)
    
    # Nesneyi kendi indeksine karşılık gelen test rengine boyuyoruz
    x_offset = i * kaydirma_miktarı
    bulut_nesnesi.translate([x_offset,0,0])
    tum_nokta_bulutları.append(bulut_nesnesi)
print(f"\n[BAŞARILI] Toplam {len(tum_nokta_bulutları)} dosya belleğe yüklendi.")



#5 Nokta bulutunu ekranda interaktif bir pencere açıyoruz.
print("3D görselleştirme penceresi açılıyor...")
o3d.visualization.draw_geometries(tum_nokta_bulutları,window_name=" -3D Nokta Bulutu",width=2048,height=1536)











