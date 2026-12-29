# Rondo　从通用旋升结构到镜头

## 比例和结构依据

[UKPACK UK302 公开规格](https://www.ukpackchina.com/products/refillable-lipstick-tube-packaging/)给出的圆柱管外径为 20.30 ± 0.20 mm，全高 80.00 ± 0.50 mm，杯孔 12.00 ± 0.10 mm。这三项用于确认外部比例和膏芯尺度。样品列出 PET 包装，片中材质自定为金属饰层、墨黑缎面与不同粗糙度的膏体，不借用该产品的标志、造型装饰、容量或重量数据。

[Topfeel 关于口红管构造的资料](https://www.topfeelpack.com/news/introduction-of-lipstick-tube-structure/)和[装配概述](https://www.topfeelpack.com/news/lipstick-making-starts-with-the-lipstick-tube/)说明杯座、叉管、螺旋件、外套和旋转底座的功能分工。设计采用两侧导向销随转动叉管旋转，同时沿固定螺旋开口上升。原料、扭矩、实际公差配合、特定卡扣和专利结构均不从公开外观推断。

## 可复核的本片设计

1 场景单位对应 38 mm。以第一镜闭合帧的求值顶点测量外包络。圆角方柱的盖与底座均为对边约 20.064 mm、全高约 79.572 mm、杯孔 12.00 mm，详见 09_evidence/Views/Dimensions.csv。单件表内径向数值是对各自局部轴的包络，圆环以外的数值不等于实际孔径。
 
- 膏芯截面直径约 11.84 mm。杯底在膏芯底端随动，双侧导向销与叉管同角，限位对应全行程 34.01 mm、转角约 108.29°。本片只用 54% 的行程，实际升程 18.3654 mm、旋角约 58.48°，斜面最高点高于筒口约 16.09 mm。局部位置与转角有明确止挡。Travel.csv 含升程、转角、销槽相位和支座间距。圆角约 1.74 mm、金边上方闭合缝约 0.342 mm、盖侧壁约 0.969 mm、盖顶约 1.102 mm 均为设计选值。
- 三色使用独立网格和材质，配色为莓红、暖珊瑚和裸粉。斜切面由带弧过渡的轮廓网格形成。底座转动时，缎面边缘反射自然转移。
- 结构视图取自同一工程。爆炸图从左至右为盖、金属外套、双螺旋槽件、双直槽叉管、杯组件、膏芯和旋转底座。仅为说明调整间距和视角。
- 导向旋升由关键帧和限位控制。盖体、轴向总成和整片摄影台的支承机构实际落座使用三镜各自的刚体缓存。质感和时序用于广告表达，未做实体样机、加工公差、磨损寿命或力学标定。

## 表面与收口

[CHANEL Rouge Allure Velvet](https://www.chanel.com/sg/makeup/p/162620/rouge-allure-velvet-luminous-matte-lip-colour/) 的产品文字介绍黑金壳的开合，[L’Extrait](https://www.chanel.com/sg/makeup/p/163854/rouge-allure-lextrait-high-intensity-lip-colour-concentrated-radiance-and-care-refillable/) 强调细长形态。[Hermès Rouge H](https://www.hermes.com/us/en/product/matte-lipstick-rouge-h-V60001MV085/) 的说明提到漆面、抛光和拉丝金属的对比。另参考了 [Dior](https://www.dior.com/en_us/beauty/products/rouge-dior-E000000021.html) 和 [Guerlain](https://www.guerlain.com/sg/en-sg/p/rouge-g-le-marbre-case-P043941.html) 的产品页面作为类别索引。部分品牌大图不能独立载入，未据此推断其内部尺寸、机构或准确的光泽值。

本片以自定义圆角方柱、拔盖、香槟色套筒、薄边和无标记缎面为主。外盖内口有圆形导向套，在闭合时套过固定颈座，旋升前先将盖取下。内筒和底座之间有轴套衔接。反射由可编辑渐变灯卡控制，包含为控制噪点而简化的漫反射与环境遮蔽。无第三方图像、商标、模型或商品数据进入纹理。全部自定尺寸仅用于动画。

第三镜中三支产品共用一张深色摄影台面。每支壳体对台面垂直间隙由求值网格包围盒按 120 帧 × 3 件检查。摄影台与产品一起作竖向沉降，中心产品沿台面后移 9.69 mm，三件底面共面。
