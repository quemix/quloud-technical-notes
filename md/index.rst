分子シミュレーション
====================

原子の運動を計算する方法と、軌跡から構造や相の変化、分子の振動、原子の拡散を読み取る方法を学びます。熱浴が各原子の速度に作用する場合と全体の速度を一律に変える場合を比べます。結合長の拘束によって時間刻みと自由度がどう変わるかを考えます。周期境界における静電相互作用を、粒子対で足す部分と格子で計算する部分に分けます。演算精度と時間刻みを変えて、拘束のある分子の圧力に現れる誤差を調べます。軌跡の時間相関から平均の統計誤差を見積もり、複数の平均を比べるときにその誤差がどう伝わるかを学びます。第一原理分子動力学では、電子の扱いが時間刻みや分子の振動数をどう変えるかを学びます。拡散の温度依存性を、1回の移動で越えるエネルギー障壁と結びつけて考えます。

.. toctree::
   :maxdepth: 1
   :titlesonly:
   :numbered: 1

   ensembles
   stochastic_thermostats
   constraints
   long_range_electrostatics
   floating_point_precision
   statistical_errors
   ab_initio_md
   heating_simulation
   rdf
   vibrational_spectra
   diffusion
   thermal_activation
   mlip
