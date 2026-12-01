結晶構造と回折強度
==================

前の2章では格子だけを扱いました。この章では、単位胞内の原子の位置を\ :ref:`分率座標<coordinates>`\ で表し、結晶構造を格子と原子の座標の組として書きます。
分率座標と計量行列を使って原子間距離を求めます。また、ある並進が原子の種類も含めて配置を保つかを調べ、中心並進かどうかを判定します。
続いて、同じ結晶を別の原点や基本単位胞・超胞で表したときに\ :ref:`原子座標<atomic-coordinate-transform>`\ がどう変わるかを導きます。
次に、電子密度やポテンシャルのように格子と同じ周期をもつ関数を\ :ref:`フーリエ級数<periodic-fourier-series>`\ で表し、
原子ごとの寄与を足し合わせる近似では、原子の位置が各項の位相を決めます。
最後に、散乱波について同様の和を\ :ref:`構造因子<scattering-structure-factor>`\ として、原子の配置が回折の反射強度にどう現れるかを調べます。

.. toctree::
   :maxdepth: 1
   :titlesonly:

   coordinates
   atomic_coordinate_transform
   periodic
   structure_factor
