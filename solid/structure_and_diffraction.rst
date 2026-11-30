結晶構造と回折強度
==================

前の2章では格子だけを扱いました。この章では、単位胞内の原子の位置を\ :ref:`分率座標<coordinates>`\ で表し、結晶構造を格子と原子の座標の組として書きます。
この座標を使うと、計量行列から原子間の距離を求め、ある並進が原子の種類まで含めて中心並進になるかを判定できます。
続いて、同じ結晶を別の原点・基本単位胞・超胞で表したときに\ :ref:`原子座標<atomic-coordinate-transform>`\ がどう変わるかを導きます。
次に、電子密度やポテンシャルのように格子と同じ周期をもつ関数を\ :ref:`フーリエ級数<periodic-fourier-series>`\ で表し、
その係数が原子の位置による位相因子の和になることを見ます。
最後に、この和を\ :ref:`構造因子<scattering-structure-factor>`\ として、原子の配置が回折の反射強度にどう現れるかを調べます。

.. toctree::
   :maxdepth: 1
   :titlesonly:

   coordinates
   atomic_coordinate_transform
   periodic
   structure_factor
