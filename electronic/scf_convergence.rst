.. _scf-convergence:

SCFの収束と密度の混合
=====================

電子密度からポテンシャルを作り、軌道を解き直すと、初めに置いた密度とは少し違う密度が返ってくる。
その差を次の入力にどれだけ戻すかで、計算が解に近づくことも、二つの密度の間を行き来することもある。
この反復を波長ごとに調べると、金属の大きなセルで混合が難しくなる理由が分かる。エネルギーの変化が小さくなった後も、圧力を求めるにはどこまで密度を収束させる必要があるだろうか。

**前提知識**: :ref:`Kohn–Sham方程式<kohn-sham-dft>`、:ref:`基底の打ち切り<basis-set-cutoff>`、:ref:`金属の占有とスメアリング<metal-bz-integration>`。

**学習目標**:

* 自己無撞着計算（SCF）の残差を定義し、密度誤差の各成分が縮む条件を求める。
* 長波長の密度揺らぎを抑える前処理と、反復の履歴から補正を選ぶ混合法の働きを説明する。
* エネルギーと力・応力の誤差の次数を区別し、目的の量に必要な収束精度を判断する。

.. _scf-fixed-point:

入力密度、出力密度、残差
------------------------

イオンの位置、セル、電子数を固定する。入力密度 :math:`n` からKohn–Sham方程式を一度解いて
出力密度を作る操作を :math:`F` と書く。反復 :math:`i` で計算できる差が残差 :math:`R_i` である。

.. math::
   :label: scf-map

   n_{\rm out}=F[n_i],\qquad R_i=F[n_i]-n_i,\qquad F[n_*]=n_* .

求めたい密度 :math:`n_*` はこの写像の不動点である。誤差 :math:`e_i=n_i-n_*` は解を知らないと測れないが、
残差は出力と入力だけで測れる。どちらの密度も同じ数の電子を含むため、残差の空間積分はゼロになる。

ここでは（Hartree）原子単位を使い、クーロン核は波数表示で :math:`4\pi/G^2` となる。入力密度をわずかに変えると、有効ポテンシャルは
:math:`\delta v_{\rm eff}=K\delta n` だけ変わる。核 :math:`K=\delta(v_{\rm H}+v_{\rm xc})/\delta n` には
Hartree項と交換相関項が入る。独立粒子の静的応答 :math:`\chi_0` はこのポテンシャル変化を出力密度の変化に写す。
解の近くで一次まで取れば、

.. math::
   :label: scf-response

   \delta n_{\rm out}=\chi_0 K\delta n,\qquad
   R_i\simeq -D e_i,\qquad D=I-\chi_0 K .

:math:`I` は恒等演算子である。Hartree項だけを残してクーロン核を :math:`v` とすると、
ポテンシャルに作用する誘電行列は :math:`\varepsilon=I-v\chi_0` となる（乱雑位相近似）。
密度に作用する :math:`D` では積の順序が逆になる。一様な系の各波数では両者は同じ数になる。

.. _linear-mixing:

線形混合で誤差が縮む条件
------------------------

残差の一定割合 :math:`\alpha` を入力に戻す方法を **線形混合** という。
式\ :eq:`scf-response`\ を代入すると、誤差の更新は

.. math::
   :label: scf-simple

   n_{i+1}=n_i+\alpha R_i,\qquad e_{i+1}\simeq(I-\alpha D)e_i

となる。:math:`D` が対角化でき、その固有値がすべて実数で正とする。:math:`\chi_0` が負の半定値で :math:`K` が正の半定値なら、
:math:`D` は対称行列 :math:`I+(-\chi_0)^{1/2}K(-\chi_0)^{1/2}` と相似なので、この仮定が成り立つ。固有値 :math:`\lambda` に沿う誤差は
1回で :math:`1-\alpha\lambda` 倍になる。この数が負なら符号が反転し、絶対値が1以上なら誤差は減衰しない。
すべての成分が減衰する条件は :math:`0<\alpha<2/\lambda_{\max}` である。

最大と最小の固有値の成分が同じ絶対値で縮むように選ぶと、1回あたりの縮小率の最大値 :math:`\max_\lambda|1-\alpha\lambda|` が最小になる。
:math:`1-\alpha\lambda_{\min}=-(1-\alpha\lambda_{\max})` を解けば

.. math::
   :label: scf-condition

   \alpha_{\rm opt}=\frac{2}{\lambda_{\max}+\lambda_{\min}},\qquad
   \rho_{\rm opt}=\frac{\kappa-1}{\kappa+1},\quad
   \kappa=\frac{\lambda_{\max}}{\lambda_{\min}} .

:math:`\rho_{\rm opt}` は、このとき最も遅い成分が1回の更新で縮む割合である。
固有値の比 :math:`\kappa` が大きいと、小さな混合割合で振動を止めても小さな固有値に対応する誤差は1回の更新でほとんど減らない。
これは線形化した反復の性質で、初期密度が解から遠い場合の収束を保証する条件ではない。

.. _charge-sloshing:

電荷のスロッシングとKerker型の前処理
------------------------------------

金属のセルの片側に電子がわずかに偏ると、長距離のHartreeポテンシャルが次の反復で電子を反対側に押し戻す。
偏りが向きを変えながら過大に補正される振動を **電荷のスロッシング** と呼ぶ。
3次元の一様金属で交換相関核を省き、長波長の応答をThomas–Fermi近似で表そう。
:math:`G=|\boldsymbol G|>0`、遮蔽波数を :math:`k_{\rm TF}`\ （:math:`k_{\rm TF}^2=4\pi g(E_{\rm F})`、:math:`g(E_{\rm F})` は単位体積あたりのFermi準位の状態密度）とすると

.. math::
   :label: scf-metal-kernel

   v(G)=\frac{4\pi}{G^2},\quad \chi_0(G)\simeq-\frac{k_{\rm TF}^2}{4\pi},
   \qquad D(G)\simeq 1+\frac{k_{\rm TF}^2}{G^2} .

長さ :math:`L` の方向の最小波数は :math:`2\pi/L` である。セルを2倍にすると、その成分の :math:`D-1` は4倍になる。
一方、ギャップのある一様な絶縁体を模した長波長応答 :math:`\chi_0(G)\propto-G^2` なら、この発散は起こらない。

Kerker型の前処理 [ScfKerker]_ は、混合前の残差を波数ごとに重み付けする。

.. math::
   :label: scf-kerker-factor

   n_{i+1}(G)=n_i(G)+\alpha P(G)R_i(G),\qquad
   P(G)=\frac{G^2}{G^2+q_0^2} .

:math:`q_0` はどの波長から補正を抑えるかを決める逆長さである。
上の金属模型では :math:`q_0=k_{\rm TF}` と置くと :math:`P(G)D(G)=1` になり、全波長で誤差が同じ割合で縮む。
電子数を担う :math:`G=0` 成分は初めから固定しておく。

.. _pulay-mixing:

Pulay混合で過去の残差を打ち消す
-------------------------------

複数の方向の誤差が混じると、一つの残差からは解の方向を決めにくい。
PulayのDIIS（direct inversion in the iterative subspace） [ScfPulay]_ を密度混合に用いると、
過去の入力と出力から次の入力を組み立てられる。同じ考え方は、それ以前にAnderson混合 [ScfAnderson]_ として示されている。

履歴にある入力を :math:`n_j`、残差を :math:`R_j` とする。係数 :math:`c_j` の和を1に保てば、
線形化した写像では、組み合わせた密度での残差は残差の同じ組み合わせになる。
実数の密度に対し、残差の内積行列を :math:`B_{jk}=\langle R_j,R_k\rangle` と定める。
残差のノルムの2乗の半分に制約項を加えた量は

.. math::
   :label: scf-diis-minimum

   \mathcal L=\tfrac12 c^{\mathsf T}Bc-\eta(\boldsymbol 1^{\mathsf T}c-1)

である。:math:`\boldsymbol 1` は全成分が1の列ベクトル、:math:`\eta` はLagrange乗数である。
:math:`c` と :math:`\eta` で微分すると、求める係数と次の入力は

.. math::
   :label: scf-diis-update

   Bc=\eta\boldsymbol 1,\qquad \boldsymbol 1^{\mathsf T}c=1,\qquad
   n_{i+1}=\sum_j c_j(n_j+\alpha R_j)

となる。似た残差だけが履歴に残ると係数を決めにくくなるため、履歴の長さや線形従属の扱いも反復に効く。
この混合法と、不完全な基底による\ :ref:`Pulay応力<pulay-stress>`\ は、同じ人名を含む別の概念である。

.. _broyden-mixing:

Broyden混合で密度の応答を見積もる
---------------------------------

Broyden法 [ScfBroyden]_ は残差の変化を使ってヤコビ行列の近似を更新する。例えば :math:`D=-\partial R/\partial n` の
近似 :math:`H_i` を使い、:math:`H_i s_i=R_i` を解いて密度を :math:`s_i` だけ進める。
次に測った残差との差を :math:`y_i=R_i-R_{i+1}` とすれば、更新後の行列には
:math:`H_{i+1}s_i=y_i` を要求できる。この条件を満たすランク1の補正の一つは

.. math::
   :label: scf-broyden-step

   H_{i+1}=H_i+\frac{(y_i-H_i s_i)s_i^{\mathsf T}}{s_i^{\mathsf T}s_i} .

この補正を加えると、更新後の行列は、直前の密度変化から二つの反復の残差の差を再現する。電子状態計算向けにはJohnsonの改良法 [ScfJohnson]_ もある。
計算事例で使うQuantum ESPRESSOは密度をBroyden型で混合し、``mixing_beta`` は混合の割合、``mixing_mode`` は組み合わせる遮蔽（前処理）の種類
（``'plain'``、``'TF'``、``'local-TF'``）を指定する [BasisQeInput]_。
OpenMXの ``scf.Mixing.Type`` に指定する ``RMM-DIISK`` は、波数空間で表した電子密度を、Kerker型の重みを付けたPulay型の方法（RMM-DIIS）で混合する方式である [ScfOpenmxMixing]_。

.. _scf-occupations:

フェルミ準位付近の占有の振動
----------------------------

金属では、二つの準位が反復のたびにフェルミ準位をまたぐと、電子の占有先が交代する。
このような入れ替わりは密度を不連続に変え、解の近くで写像を線形化する根拠を失わせる。
\ :ref:`スメアリング<smearing>`\ を使うと、準位が動いても占有数が連続的に変化する。
幅を広げると写像は滑らかになるが、計算する占有分布とエネルギーも変わる。

.. _scf-convergence-criteria:

エネルギーと力・応力の収束判定
------------------------------

自己無撞着な基底状態では、電子数を保つ密度変化に対してエネルギーが停留する [DftHohenberg1964]_ [DftKohnSham1965]_。
微分可能なエネルギー汎関数を固定構造・固定基底で展開すると、一次項は化学ポテンシャル :math:`\mu` と
電子数変化の積 :math:`\mu\int e_i\,d\boldsymbol r=0` になる。二次変分を :math:`A` とすれば

.. math::
   :label: scf-stationary-error

   E[n_*+e_i]-E[n_*]=\tfrac12\langle e_i,A e_i\rangle+O(\|e_i\|^3).

入力密度から一度だけ軌道を解いて評価するHarris–Foulkesエネルギーも、自己無撞着点近傍で一次の誤差が消える
[ScfHarris]_ [ScfFoulkes]_。ただし、連続する2回のエネルギー差は、真の解とのエネルギー差とは異なる。
Quantum ESPRESSOの ``conv_thr`` はSCFによるエネルギー誤差の推定値に対する閾値（セル全体、Ry）である [BasisQeInput]_。

一方、イオン座標を :math:`X` とすると、イオンに働くHellmann–Feynman力には :math:`-\int n\,\partial v_{\rm ext}/\partial X\,d\boldsymbol r` が入る。
密度を :math:`e_i` だけ誤ったとき、この項の誤差は :math:`e_i` の一次である。
ひずみに関する微分から求める応力にも、一般に一次の誤差が残る。
密度誤差を1桁減らすと、エネルギー誤差は約2桁減るが、力の誤差は約1桁しか減らない。
そのため、エネルギー誤差の推定値（``conv_thr`` など）で止めた計算では、力や応力がまだ収束していないことがある。構造緩和では同じ構造のままSCF閾値を厳しくし、
力や応力の差が、緩和で判定したい力や応力より小さくなったかを調べる。

.. _scf-initial-guess:

初期密度と複数の自己無撞着解
----------------------------

孤立原子の密度の重ね合わせは初期値の一例である。電子数が等しくても、初期のスピン配置が異なれば
別の不動点に達しうる。\ :ref:`スピン非制限計算<spin_restriction>`\ や\ :ref:`Hubbard模型の平均場<hubbard-mean-field>`\ では、
残差が小さいことだけから最低エネルギーの解かどうかを決められない。

:ref:`Born–Oppenheimer分子動力学（BOMD）<ab-initio-md>`\ では、直前のイオン配置で求めた密度や軌道を次の初期値に使える。
ただし直前の密度をそのまま初期値に使うと時間反転対称性が崩れ、SCF誤差が力に残ると全エネルギーが系統的にずれうる。
拡張ラグランジアンBOMD [ScfNiklasson]_ は、密度の補助自由度を時間反転対称に時間発展させて初期値を作る。

.. _scf-example:

説明用の事例：周期セルの密度応答
--------------------------------

長波長成分の働きだけを取り出すため、1方向に並ぶ密度の余弦成分を使う。長さとエネルギーを模型単位で測り、
:math:`m=1,\ldots,L/2`、:math:`G_m=2\pi m/L` とする。各成分の振幅 :math:`x_m` に強さ :math:`h` の
外場が :math:`b_m=1/m` の重みで結合する。次のエネルギーの停留条件を残差ゼロの方程式として解く。

.. math::
   :label: scf-example-model

   \begin{aligned}
   E(x,h)&=\tfrac12\sum_m D_m x_m^2-h\sum_m b_m x_m,\\
   R_m&=h b_m-D_m x_m,\qquad x_{*,m}=h b_m/D_m .
   \end{aligned}

金属型は :math:`D_m=1+1/G_m^2`、絶縁体型は :math:`D_m=1+1/(1+G_m^2)` とした。
この模型はバンドを解かず、金属と絶縁体の長波長応答を直接与える。
:math:`h=1`、初期密度 :math:`x=0`、:math:`\alpha=0.4` とし、
:math:`\|R_i\|_2/\|R_0\|_2<10^{-8}` に初めて達する更新回数を数えた。
Kerkerは :math:`q_0=1`、DIISは直近6組までの残差、Broydenは :math:`H_0=I/\alpha` を使った。
金属型の :math:`D_m` は :math:`k_{\rm TF}=1` の式\ :eq:`scf-metal-kernel`\ と同じ形なので、:math:`q_0=1` のKerkerでは
全成分が毎回 :math:`1-\alpha=0.6` 倍になり、更新回数は :math:`L` によらない。
この模型では、残差をエネルギーの負の勾配 :math:`-\partial E/\partial x_m` と同一視している。

表の線形混合の列では、セルを長くすると金属型だけが収束条件を外れる。

.. list-table:: セル長と応答の型を変えたときの更新回数
   :header-rows: 1

   * - 応答
     - :math:`L`
     - 線形
     - Kerker
     - DIIS
     - Broyden
   * - 金属型
     - 8
     - 30
     - 37
     - 5
     - 8
   * - 金属型
     - 16
     - 発散
     - 37
     - 12
     - 14
   * - 金属型
     - 32
     - 発散
     - 37
     - 22
     - 17
   * - 絶縁体型
     - 8
     - 30
     - 65
     - 5
     - 8
   * - 絶縁体型
     - 16
     - 29
     - 174
     - 9
     - 13
   * - 絶縁体型
     - 32
     - 28
     - 615
     - 12
     - 14

金属型の :math:`L=16` では :math:`D_1=7.48` で、線形混合は最長波長の誤差を毎回約 :math:`-1.99` 倍する。
\ :numref:`fig-scf-mixing-errors`\ の左で、この系列だけが右上がりになる。
一方、絶縁体型では長波長を抑えすぎると収束が遅れる。表では同じKerker因子を使うと
:math:`L=32` の絶縁体型に615回を要する。

.. figure:: images/scf_mixing_errors.svg
   :name: fig-scf-mixing-errors
   :width: 680px
   :alt: 金属型で線形混合の残差が増大し、他の3法では減衰する。密度誤差の方向を固定すると共役な力とエネルギーの誤差は異なる傾きを示す。

   左は金属型（:math:`L=16`）で4法により密度を更新したときの相対残差（水平線は停止閾値）。右は密度を解から一定方向にずらしたときのエネルギーと共役な力の絶対誤差。

外場に共役な力は :math:`-\partial E/\partial h=\sum_m b_m x_m` である。右図では、同じ金属型の系で
:math:`x=(1+t)x_*` と置き、:math:`t` を1から :math:`10^{-6}` まで変えた。相対残差は :math:`|t|`、
エネルギー誤差は :math:`t^2\sum_m D_m x_{*,m}^2/2`、力の絶対誤差は :math:`|t\sum_m b_m x_{*,m}|` となる。
両対数で測った傾きはそれぞれ2と1である。

.. _scf-limits:

解釈と限界
----------

この小さな模型は1方向の線形応答を指定している。実際の3次元結晶の反復回数や最適な混合割合は、
密度の非線形な応答、構造、占有、基底、初期値、前処理によって変わる。極端に近づいた原子や縮退した占有、
競合する磁気解が原因のときは、混合割合を小さくするだけでは解決しない。

SCFの残差が小さいとは、選んだ計算条件で密度が自己無撞着になったという意味である。
\ :ref:`k点サンプリング<kpoint_sampling>`、\ :ref:`基底の打ち切り<basis-set-cutoff>`、スメアリング幅を変えたときの
物性値の収束には、それぞれ独立の検討が要る。ハイブリッド汎関数での交換の扱いや、共役勾配法などによる
軌道の直接最小化では、反復の対象や誤差の測り方も変わる。

関連資料
--------

* :ref:`structure-optimization`
* `CuとSiのk点収束 <https://example.quloud-platform.quemix.com/kpoints/kpoint_convergence.html>`_ と
  `計算条件と圧力のばらつき <https://example.quloud-platform.quemix.com/kpoints/reproduction.html>`_
* `Cuの格子定数 <https://example.quloud-platform.quemix.com/cu_lattice/lattice_constant.html>`_

参考文献
--------

* DFTK developers, `Self-consistent field methods <https://docs.dftk.org/stable/guide/self_consistent_field/>`_.

.. [ScfKerker] G. P. Kerker, “Efficient iteration scheme for self-consistent pseudopotential calculations,”
   *Phys. Rev. B* **23**, 3082–3084 (1981), `doi:10.1103/PhysRevB.23.3082 <https://doi.org/10.1103/PhysRevB.23.3082>`__.
.. [ScfPulay] P. Pulay, “Convergence acceleration of iterative sequences. The case of SCF iteration,”
   *Chem. Phys. Lett.* **73**, 393–398 (1980), `doi:10.1016/0009-2614(80)80396-4 <https://doi.org/10.1016/0009-2614(80)80396-4>`__.
.. [ScfAnderson] D. G. Anderson, “Iterative procedures for nonlinear integral equations,”
   *J. ACM* **12**, 547–560 (1965), `doi:10.1145/321296.321305 <https://doi.org/10.1145/321296.321305>`__.
.. [ScfBroyden] C. G. Broyden, “A class of methods for solving nonlinear simultaneous equations,”
   *Math. Comp.* **19**, 577–593 (1965), `doi:10.1090/S0025-5718-1965-0198670-6 <https://doi.org/10.1090/S0025-5718-1965-0198670-6>`__.
.. [ScfJohnson] D. D. Johnson, “Modified Broyden's method for accelerating convergence in self-consistent calculations,”
   *Phys. Rev. B* **38**, 12807–12813 (1988), `doi:10.1103/PhysRevB.38.12807 <https://doi.org/10.1103/PhysRevB.38.12807>`__.
.. [ScfHarris] J. Harris, “Simplified method for calculating the energy of weakly interacting fragments,”
   *Phys. Rev. B* **31**, 1770–1779 (1985), `doi:10.1103/PhysRevB.31.1770 <https://doi.org/10.1103/PhysRevB.31.1770>`__.
.. [ScfFoulkes] W. M. C. Foulkes and R. Haydock, “Tight-binding models and density-functional theory,”
   *Phys. Rev. B* **39**, 12520–12536 (1989), `doi:10.1103/PhysRevB.39.12520 <https://doi.org/10.1103/PhysRevB.39.12520>`__.
.. [ScfNiklasson] A. M. N. Niklasson, “Extended Born–Oppenheimer molecular dynamics,”
   *Phys. Rev. Lett.* **100**, 123004 (2008), `doi:10.1103/PhysRevLett.100.123004 <https://doi.org/10.1103/PhysRevLett.100.123004>`__.
.. [ScfOpenmxMixing] OpenMX developers, “SCF convergence basics,” *OpenMX Ver. 4.0 User's Manual*, Sec. 16.1,
   `https://openmx-square.org/openmx_man4.0/s16_1_scf-convergence-overview.html <https://openmx-square.org/openmx_man4.0/s16_1_scf-convergence-overview.html>`__.
