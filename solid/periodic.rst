.. _periodic:

=======================
周期関数とフーリエ級数
=======================

結晶中の電子密度やポテンシャルは、格子と同じ周期をもつ位置の関数である。
\ :ref:`逆格子ベクトルと並進の位相<reciprocal-lattice-vectors>`\ では、格子並進で位相が変わらない平面波の波数が逆格子ベクトルに限られることを示した。
ここではこの結果を使って、周期関数を逆格子ベクトルの平面波で展開し、展開係数を単位胞の積分で求める。
最後に、原子の電子密度を重ね合わせた密度の係数が、各原子の位置による位相因子の和になることを示す。
この係数は、次の記事で回折の\ :ref:`構造因子<scattering-structure-factor>`\ として現れる。また、後の章の\ :ref:`ブロッホの定理<blochstheorem>`\ では、波動関数のうち格子と同じ周期をもつ部分を表すときにも使う。

**前提知識**: :ref:`逆格子ベクトルと並進の位相<reciprocal-lattice-vectors>`、:ref:`分率座標<coordinates>`、
:ref:`格子と原子の座標で結晶構造を書く<crystal-structure-coordinates>`。

**学習目標**:

* 格子と同じ周期をもつ関数のフーリエ級数に、逆格子ベクトルの波数だけが現れる理由を説明できる。
* フーリエ係数を単位胞の積分で求め、実数の関数では係数がどう対になるかを示せる。
* 原子の電子密度を重ね合わせた密度のフーリエ係数を、原子の位置による位相因子の和として書ける。

.. _periodic-function:

格子と同じ周期の関数
--------------------

結晶中の電子密度やポテンシャルは、任意の格子ベクトル :math:`\boldsymbol R` について

.. math::
   :label: periodic0

   \rho(\boldsymbol r+\boldsymbol R)=\rho(\boldsymbol r)

を満たす、格子と同じ周期の関数である。
この関数は1つの単位胞の中での値で決まり、他の胞の値は格子並進で写した値になる。

.. _periodic-fourier-series:

フーリエ級数
------------

このような周期関数を平面波の重ね合わせ（フーリエ級数）で表すと、格子並進で位相が変わらない波数だけが寄与する。
波数の異なる平面波は互いに一次独立なので、和全体が式\ :eq:`periodic0`\ を満たすには、各平面波がそれぞれ格子並進で変わらなければならないからである。
したがって、和をとる範囲は逆格子ベクトル :math:`\boldsymbol G` の全体に限られ、

.. math::
   :label: periodic-fourier

   \rho(\boldsymbol r)=\sum_{\boldsymbol G}\rho_{\boldsymbol G}\,e^{i\boldsymbol G\cdot\boldsymbol r}

と展開できる。ここで :math:`\rho_{\boldsymbol G}` は、平面波 :math:`e^{i\boldsymbol G\cdot\boldsymbol r}` がどれだけ含まれるかを表すフーリエ係数である。
:math:`\boldsymbol r` を格子ベクトル :math:`\boldsymbol R` だけ平行移動しても、各平面波に掛かる因子が :math:`e^{i\boldsymbol G\cdot\boldsymbol R}=1` となるため、和の各項は変わらず、式\ :eq:`periodic0`\ の周期性が保たれる。

逆格子ベクトルを :math:`\boldsymbol G=B\boldsymbol h`\ （:math:`\boldsymbol h\in\mathbb Z^3`）、位置を分率座標で :math:`\boldsymbol r=A\boldsymbol s` と書くと、
:math:`A^\top B=2\pi I`\ （式\ :eq:`abortho`）より平面波の位相は

.. math::
   :label: periodic-phase-fractional

   \boldsymbol G\cdot\boldsymbol r=2\pi\,\boldsymbol h^\top\boldsymbol s

となる。分率座標が1だけ増えると位相は :math:`2\pi` の整数倍だけ変わるので、各平面波は単位胞の辺に沿って整数回振動する。

.. _periodic-fourier-coefficient:

フーリエ係数と単位胞の積分
--------------------------

係数 :math:`\rho_{\boldsymbol G}` は、単位胞の積分で求められる。
体積 :math:`V` の単位胞で、平面波と別の平面波の複素共役との積を積分すると、分率座標に変数変換（:math:`d^3r=V\,d^3s`）して式\ :eq:`periodic-phase-fractional`\ を使えば

.. math::

   \frac1V\int_{\rm cell}e^{i(\boldsymbol G-\boldsymbol G')\cdot\boldsymbol r}\,d^3r
   =\prod_{i=1}^3\int_0^1 e^{2\pi i(h_i-h'_i)s_i}\,ds_i
   =\delta_{\boldsymbol G\boldsymbol G'}

となる。整数 :math:`m\ne0` について :math:`\int_0^1e^{2\pi ims}ds=0` だからである。
式\ :eq:`periodic-fourier`\ の両辺に :math:`e^{-i\boldsymbol G\cdot\boldsymbol r}` を掛けて単位胞で積分すると、この直交性から一つの項だけが残り、

.. math::
   :label: periodic-fourier-coefficient

   \rho_{\boldsymbol G}=\frac1V\int_{\rm cell}\rho(\boldsymbol r)\,e^{-i\boldsymbol G\cdot\boldsymbol r}\,d^3r

を得る。被積分関数は格子と同じ周期をもつので、どの単位胞で積分しても同じ値になる。

係数には次の性質がある。

* :math:`\boldsymbol G=\boldsymbol 0` の係数は、単位胞での平均値 :math:`\rho_{\boldsymbol 0}=\frac1V\int_{\rm cell}\rho\,d^3r` である。電子密度なら、単位胞内の電子数を体積で割った値になる。
* 電子密度やポテンシャルのように :math:`\rho` が実数なら、式\ :eq:`periodic-fourier-coefficient`\ の複素共役をとって :math:`\rho_{-\boldsymbol G}=\rho_{\boldsymbol G}^*` が成り立つ。:math:`\pm\boldsymbol G` の二つの平面波が対になって、実数の余弦や正弦の波をつくる。

一次元の格子で格子定数を :math:`a` とした具体例を\ :numref:`fig-periodic-fourier-components`\ に示す。
第2高調波は基本波の半分の周期をもつが、どちらも :math:`a` だけ平行移動すると元の値に戻る。
このため、二つの波の成分と定数項を足し合わせた密度も、周期 :math:`a` ごとに同じ形を繰り返す。
この密度 :math:`1+0.35\cos(2\pi x/a)+0.2\cos(4\pi x/a)` の係数は、:math:`\rho_0=1`、:math:`\rho_{\pm2\pi/a}=0.175`、:math:`\rho_{\pm4\pi/a}=0.1` で、それ以外の逆格子ベクトルでは0である。
:math:`\pm G` の係数が等しい実数になるのは、密度が実数で、しかも :math:`x\to-x` で変わらない偶関数だからである。

.. figure:: images/periodic_fourier_components.svg
   :name: fig-periodic-fourier-components
   :alt: 基本波は距離aで1周期、第2高調波は同じ距離で2周期を描く。二つの波と定数を足した密度も距離aごとに同じ形を繰り返す。
   :width: 100%
   :align: center

   上段の :math:`0.35\cos(2\pi x/a)` は :math:`G=\pm2\pi/a`、
   中段の :math:`0.2\cos(4\pi x/a)` は :math:`G=\pm4\pi/a` の平面波の組に対応する。
   下段はこの二成分に :math:`G=0` の定数項1を足した密度の模式例。
   縦の破線が周期一つ分の境界を示す。

.. _periodic-atomic-sum:

原子の密度の重ね合わせ
----------------------

結晶の電子密度を、単位胞内の各原子 :math:`j` の密度 :math:`\rho_j` を原子の位置 :math:`\boldsymbol r_j` に置いて、すべての格子並進について足し合わせたもので近似する。

.. math::

   \rho(\boldsymbol r)=\sum_{\boldsymbol R}\sum_j\rho_j(\boldsymbol r-\boldsymbol r_j-\boldsymbol R)

これを式\ :eq:`periodic-fourier-coefficient`\ に代入し、各項で :math:`\boldsymbol r-\boldsymbol R` を新しい積分変数にとると、:math:`e^{-i\boldsymbol G\cdot\boldsymbol R}=1` なので被積分関数は :math:`\rho_j(\boldsymbol r-\boldsymbol r_j)\,e^{-i\boldsymbol G\cdot\boldsymbol r}` になり、
積分領域は :math:`-\boldsymbol R` だけずれた胞になる。すべての :math:`\boldsymbol R` にわたるこれらの胞は全空間を重なりなく埋めるので、単位胞での積分と格子並進の和が、全空間での積分にまとまる。
さらに積分変数を :math:`\boldsymbol r-\boldsymbol r_j` に取り替えれば、

.. math::
   :label: periodic-atomic-sum

   \rho_{\boldsymbol G}=\frac1V\sum_j f_j(\boldsymbol G)\,e^{-i\boldsymbol G\cdot\boldsymbol r_j},\qquad
   f_j(\boldsymbol G)=\int\rho_j(\boldsymbol r)\,e^{-i\boldsymbol G\cdot\boldsymbol r}\,d^3r

となる。各原子の寄与は、原子自身の密度のフーリエ変換 :math:`f_j` に、位置による位相因子 :math:`e^{-i\boldsymbol G\cdot\boldsymbol r_j}=e^{-2\pi i\,\boldsymbol h^\top\boldsymbol s_j}` を掛けたものである。
全原子を同じだけ動かしても共通の位相因子が掛かるだけだが、原子どうしの相対的な位置が変われば位相因子の重なり方が変わり、係数の大きさが変わる。
この和は、次の記事で扱うX線回折の\ :ref:`構造因子<scattering-structure-factor>`\ と同じ形をしている。

関連資料
--------

* :ref:`reciprocal-lattice` — 逆格子ベクトルと並進の位相。
* :ref:`blochstheorem` — 周期ポテンシャル中の電子の波動関数。
* :ref:`structure-factor` — 原子散乱因子、構造因子と回折強度。

.. raw:: html

   <script src="../_static/js/legacy-anchors.js"></script>
