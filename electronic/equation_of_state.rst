.. _equation-of-state:

状態方程式と体積弾性率
======================

結晶を圧縮すると、平衡体積を少し外れただけでも圧力が生じる。どれだけの圧力が要るかは、
全エネルギーと体積の曲線の曲がり方から分かる。同じ結晶について応力からも圧力を求められる。
エネルギー曲線の傾きと応力から得た圧力を比べると、平衡格子定数のずれが当てはめに由来するのか、基底に由来するのかを調べられる。

**前提知識**: :ref:`structure-optimization`、:ref:`variable-cell-optimization`、:ref:`basis-set-cutoff`

**学習目標**:

* エネルギー曲線の極小、曲率、三次の微分を、平衡体積、体積弾性率、その圧力微分に対応づける。
* 2次式と状態方程式の当てはめを、体積の範囲と残差から評価する。
* 平面波を選び直す条件をもとに、エネルギー曲線と応力が与える平衡格子定数の差を説明する。

.. _bulk-modulus:

体積の変化と圧力の変化
----------------------

絶対零度で原子核を静止させ、同じ構造の結晶を等方的に伸縮させる。各体積で許した内部座標は緩和する。
体積 :math:`V` と全エネルギー :math:`E` は同じ数の原子について取る。
引張を正とする\ :eq:`structure-stress-variation`\ に静水圧 :math:`\sigma_{ab}=-P\delta_{ab}` を代入すると、
:math:`\delta E=-P\delta V` になる [OptNielsenMartin1985]_ 。したがって圧縮を正とする圧力と体積弾性率は

.. math::
   :label: eos-bulk

   P=-\frac{\mathrm dE}{\mathrm dV},\qquad
   B=-V\frac{\mathrm dP}{\mathrm dV}=V\frac{\mathrm d^2 E}{\mathrm dV^2},
   \qquad B'=\frac{\mathrm dB}{\mathrm dP}

である。小さな相対圧縮 :math:`-\mathrm dV/V` に対する圧力の増加が :math:`B` であり、
単位は圧力と同じである。圧力によるその変化率 :math:`B'` は無次元である。
外圧ゼロで安定な体積 :math:`V_0` では :math:`E'(V_0)=0`、:math:`B_0=V_0 E''(V_0)>0` となる。
以下、下付きの0はこの点での値を表す。

立方晶の格子定数 :math:`a` を横軸に取ると、曲線の曲率には体積への換算が入る。
:math:`V\propto a^3` なので :math:`\mathrm dV/\mathrm da=3V/a` であり、平衡点では
:math:`E'(V_0)\,\mathrm d^2V/\mathrm da^2` の項が消える。よって

.. math::
   :label: eos-lattice-curvature

   \left.\frac{\mathrm d^2 E}{\mathrm da^2}\right|_{a_0}
       =\frac{9V_0 B_0}{a_0^2},\qquad
   B_0=\frac{a_0^2}{9V_0}\left.\frac{\mathrm d^2 E}{\mathrm da^2}\right|_{a_0}.

面心立方（fcc）格子で1原子あたりのエネルギーを使うなら、対応する体積は :math:`a^3/4` である。

.. _quadratic-fit-bias:

2次式の頂点はなぜずれるか
--------------------------

平衡体積から同じ割合だけ圧縮・膨張しても、エネルギーの増加量は一般に異なる。
:eq:`eos-bulk`\ を微分すると :math:`B'=-1-VE'''/E''` を得る。
2次式では三階微分がゼロなので、体積で微分すると常に :math:`B'=-1` となる。
相対体積変化 :math:`x=(V-V_0)/V_0` で展開すれば、非対称性は三次の項に現れる。

.. math::
   :label: eos-volume-series

   E=E_0+B_0V_0\left[\tfrac12 x^2-\tfrac16(1+B'_0)x^3+O(x^4)\right].

例えば :math:`B'_0>-1` なら圧縮側のエネルギーが高い。左右対称の点を等しい重みで
2次式に当てはめると、三次の項の一部が一次の係数に入る。
点での平均を :math:`\langle\,\rangle`、範囲の半幅を :math:`h=\max|x|` とすると、
:math:`x^3` を :math:`x` に射影した係数は :math:`\langle x^4\rangle/\langle x^2\rangle` である。
頂点（一次係数の負値を二次係数の2倍で割ったもの）のずれは

.. math::
   :label: eos-vertex-shift

   \frac{V_{\rm fit}-V_0}{V_0}
     =\frac{1+B'_0}{6}\frac{\langle x^4\rangle}{\langle x^2\rangle}+O(h^4)

となる。体積の相対変化を区間 :math:`[-h,h]` で連続一様にサンプリングする極限では、右辺の主項は :math:`(1+B'_0)h^2/10` である。
したがって圧縮側と膨張側の点数をそろえても、範囲を広げるほど頂点は膨張側へ動きうる。

.. _murnaghan-eos:

圧力と体積弾性率を結ぶMurnaghanの式
-------------------------------------

広い範囲で圧縮側と膨張側を区別するには、圧力と体積を結ぶ状態方程式（equation of state, EOS）を使う。
Murnaghanの式 [EosMurnaghan]_ は、体積弾性率が圧力に対して直線的に変わると仮定する。
:math:`b=B'_0` と書くと、積分と境界条件 :math:`P(V_0)=0` から

.. math::
   :label: eos-murn-pressure

   B=B_0+bP,\quad
   \frac{\mathrm dP}{B_0+bP}=-\frac{\mathrm dV}{V},\quad
   P(V)=\frac{B_0}{b}\left[\left(\frac{V_0}{V}\right)^b-1\right]

を得る。もう一度積分し、:math:`E(V_0)=E_0` とすれば、エネルギー点への当てはめに使える。

.. math::
   :label: eos-murn-energy

   E(V)-E_0=\frac{B_0V_0}{b}
   \left[\frac{V}{V_0}-1+
   \frac{(V/V_0)^{1-b}-1}{b-1}\right].

ここでは :math:`b\ne0,1` とした。これらの値では各式の連続な極限を取る。
:math:`b` を一つ仮定すると、エネルギーは :math:`1,V,V^{1-b}` の線形結合になる。
したがって :math:`b` だけを探索し、残りの係数は線形最小二乗で決められる。

.. _birch-murnaghan-eos:

有限ひずみで展開するBirch–Murnaghanの式
------------------------------------------

変形後の長さを基準に測ると、等方変形のEuler的な有限ひずみは、圧縮側で正になる。
3次のBirch–Murnaghanの式 [EosBirch]_ はこのひずみで静的エネルギーを展開する。

.. math::
   :label: eos-bm-energy

   f=\tfrac12[(V_0/V)^{2/3}-1],\qquad
   E=E_0+\tfrac92 V_0 B_0 f^2[1+(b-4)f].

:math:`y=1+2f` と置けば :math:`\mathrm df/\mathrm dV=-y/(3V)` である。
:math:`q=3(b-4)/2` と書くと、エネルギーを微分した圧力と、その傾きから求めた体積弾性率は

.. math::
   :label: eos-bm-derivatives

   \begin{aligned}
   P&=3B_0 y^{5/2} f(1+qf),\\
   B&=\frac{y}{3}\frac{\mathrm dP}{\mathrm df}
    =B_0 y^{5/2}\left[5f(1+qf)+y(1+2qf)\right]
   \end{aligned}

となる。平衡点 :math:`f=0` では :math:`P=0`、:math:`B=B_0` である。一次まで展開すると
:math:`P/B_0=3f+O(f^2)`、:math:`B/B_0=1+(12+2q)f+O(f^2)` なので、
:math:`(\mathrm dB/\mathrm dP)_0=(12+2q)/3=b` となる。

エネルギーは :math:`V^{-2/3}` の3次多項式であり、その四つの係数を線形最小二乗で求められる。
当てはめた区間内で傾きがゼロかつ曲率が正の根を選び、\ :eq:`eos-bulk`\ から弾性率を求める。
4点だけでは3次式が全点を通り、残差から式の妥当性を判断できない。
極小の両側に余分な点をとると、圧縮側だけで残差が偏るか、外側の点を除いても
:math:`V_0,B_0,B'_0` が保たれるかを別々に調べられる。高圧の固体にはVinetの状態方程式も使われる [EosVinet]_ 。

.. _pulay-stress:

平面波の選び方とPulay応力
--------------------------

同じカットオフで別々に計算したエネルギー点と、セルを微小変形して計算した応力とでは、
変形に伴って保持する基底の条件が異なる [EosFrancis]_ 。
平面波を指定する整数の組を固定すると、セルが膨張したとき各波の波数は :math:`V^{-1/3}` に比例して小さくなる。
これに対し運動エネルギーの上限を固定すると、球内に新しい平面波が入り、基底の数が階段状に増える。

個々の段差をならして平面波数を球の体積で近似すると、数は :math:`V E_{\rm cut}^{3/2}` に比例する。
同じ組で測る圧力を :math:`P_{\rm set}`、一定カットオフの滑らかなエネルギー曲線から得る値を
:math:`P_{\rm cut}` とする。数を保つときの :math:`\mathrm d\ln E_{\rm cut}/\mathrm dV=-2/(3V)` を
連鎖律に入れると、等方変形に対するFrancis–Payne型の見積もりは

.. math::
   :label: eos-pulay-estimate

   P_{\rm set}-P_{\rm cut}\simeq
   \frac{2}{3V}\left(\frac{\partial E}{\partial\ln E_{\rm cut}}\right)_V

となる。例えばカットオフを上げてエネルギーが下がると、計算された応力から読む圧力は
曲線の圧力より小さくなる。応力から得た圧力を曲線の値に補正するには、負の差 :math:`P_{\rm set}-P_{\rm cut}` を引く。この有限基底に由来する応力の誤差をPulay応力と呼ぶ。
原子に付いたガウス基底では、原子を動かすと基底の中心も動くため、原子に働く力に別の微分項（Pulay力）が現れる。

銅の計算事例で使うQuantum ESPRESSO 7.5の ``vc-relax`` のように、セル最適化の途中では開始時に選んだ平面波の組を保つ実装がある。
最終セルで基底を選び直して圧力を求めると、途中で達した応力の収束条件がそのセルの指定カットオフでも成り立つか分かる。
開始体積とカットオフを変えて両方の圧力を比べた計算が
`銅の格子定数 <https://example.quloud-platform.quemix.com/cu_lattice/lattice_constant.html>`_ にある。

.. _eos-example:

説明用の事例：fcc結晶の格子和
-------------------------------

当てはめだけが生む誤差を調べるため、エネルギーと微分が既知の模型を使う。
原子間距離 :math:`r` に対しLennard–Jonesの対ポテンシャル
:math:`4\epsilon[(\sigma/r)^{12}-(\sigma/r)^6]` を使い、fcc格子の原点から
:math:`6a` 以内の隣接原子をすべて数える。距離とともに境界も伸縮するので、殻の集合は変わらない。
対を二重に数えないよう格子和を2で割ると、1原子あたりのエネルギーは

.. math::
   :label: eos-fcc-model

   \begin{aligned}
   E(V)&=C V^{-4}-D V^{-2},\qquad V_0^2=2C/D,\\
   E(V)/|E_0|&=(V_0/V)^4-2(V_0/V)^2
   \end{aligned}

となる。:math:`C,D` は格子和で決まる正の定数である。微分から
:math:`B_0=8|E_0|/V_0`、:math:`B'_0=8` を得る。この殻数では
:math:`V_0=0.91647\,\sigma^3`、:math:`B_0=75.06\,\epsilon/\sigma^3` である。

.. figure:: images/eos_fit_range.svg
   :name: fig-eos-fit-range
   :width: 620px
   :alt: 13点の体積範囲を広げると2次式の体積と弾性率の過大評価が増え、二つの状態方程式の誤差はそれより小さい。

   等間隔の13点への当てはめ。横軸は平衡体積から片側の端までの相対変化、
   縦軸は格子和の解析値に対する相対誤差。丸は2次式、四角はMurnaghan、三角はBirch–Murnaghanの式を示す。

:numref:`fig-eos-fit-range`\ の右図では、半幅を4%から12%に広げると、2次式で得た弾性率の誤差が
+1.15%から+10.73%に増える。半幅12%での体積の誤差は2次式で+1.44%、Murnaghanで+0.026%、
Birch–Murnaghanで−0.012%である。同じ範囲でも :math:`B'_0` の推定値はMurnaghanで7.80、
Birch–Murnaghanで8.07になる。体積の一致だけでは曲線の三次の微分まで決まったとは判断できない。

.. _eos-interpretation-limits:

解釈と限界
----------

当てはめの誤差は、当てはめに使う体積範囲を変えて調べる。基底の不完全さによる応力の誤差は、基底を変えて別に調べられる。
カットオフを高くすると基底の不完全さは小さくなるが、個々の平面波が出入りするため、
有限のカットオフで圧力差が単調に減る保証はない。静水圧から求めた弾性率は体積変化に対する応答だけを表す。
形を変えるひずみへの応答には、ひずみ成分に関するエネルギーの二階微分である弾性定数テンソルが必要になる。

静止格子の極小には原子核の零点振動も有限温度の振動も含まれていない。
実験の温度での格子定数や弾性率と比較するには、振動自由エネルギーの体積依存性を考える。
振動数の体積依存性を表す\ :ref:`Grüneisen定数<gruneisen-parameter>`\ と\ :ref:`熱膨張<thermal-expansion>`\ がその関係を与える。

関連資料
--------

* :ref:`variable-cell-optimization`、:ref:`basis-set-cutoff`
* `銅の格子定数の計算条件と再現手順 <https://example.quloud-platform.quemix.com/cu_lattice/reproduction.html>`__

参考文献
--------

.. [EosMurnaghan] F\. D. Murnaghan, “The Compressibility of Media under Extreme Pressures,” *Proc. Natl. Acad. Sci. USA* **30**, 244–247 (1944). https://doi.org/10.1073/pnas.30.9.244
.. [EosBirch] F\. Birch, “Finite Elastic Strain of Cubic Crystals,” *Phys. Rev.* **71**, 809–824 (1947). https://doi.org/10.1103/PhysRev.71.809
.. [EosVinet] P\. Vinet, J. Ferrante, J. H. Rose and J. R. Smith, “Compressibility of Solids,” *J. Geophys. Res.* **92**, 9319–9325 (1987). https://doi.org/10.1029/JB092iB09p09319
.. [EosFrancis] G\. P. Francis and M. C. Payne, “Finite basis set corrections to total energy pseudopotential calculations,” *J. Phys.: Condens. Matter* **2**, 4395–4404 (1990). https://doi.org/10.1088/0953-8984/2/19/007
