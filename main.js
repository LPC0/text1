
// main.js — 初始化 Cesium 并加载子目录 date/MySchool 中的 text1.glb
Cesium.Ion.defaultAccessToken = '';

const viewer = new Cesium.Viewer('cesiumContainer', {
  baseLayerPicker: false,
  infoBox: false,
  selectionIndicator: false,
  shouldAnimate: true,
});

viewer.cesiumWidget.creditContainer.style.display = 'none';

// 相机与模型位置信息（示例坐标：可替换为真实经纬度）
const longitude = 116.39744;
const latitude = 39.90918;
const height = 10.0;
const position = Cesium.Cartesian3.fromDegrees(longitude, latitude, height);

// 相对路径到你的模型文件：date/MySchool/text1.glb
const modelUrl = 'date/MySchool/text1.glb';

const entity = viewer.entities.add({
  name: '校园模型',
  position: position,
  model: {
    uri: modelUrl,
    minimumPixelSize: 64,
    maximumScale: 20000,
  }
});

entity.model.readyPromise.then(() => {
  viewer.flyTo(entity).then(() => console.log('模型加载并定位完成'));
}).otherwise((err) => {
  console.error('模型加载失败', err);
  alert('模型加载失败，请检查控制台与模型路径');
});

// 简单点击查询示例：点击模型显示名称
viewer.screenSpaceEventHandler.setInputAction(function onLeftClick(movement) {
  const picked = viewer.scene.pick(movement.position);
  if (Cesium.defined(picked) && picked.id) {
    alert('选中: ' + (picked.id.name || '模型'));
  }
}, Cesium.ScreenSpaceEventType.LEFT_CLICK);

// 视角快捷函数
function flyToTopView() {
  viewer.camera.flyTo({
    destination: Cesium.Cartesian3.fromDegrees(longitude, latitude, 500),
    orientation: {
      heading: Cesium.Math.toRadians(0.0),
      pitch: Cesium.Math.toRadians(-90.0),
      roll: 0.0,
    }
  });
}

// 底图切换函数（全局可调用）
function setBaseMap(type) {
  // 移除现有底图
  viewer.imageryLayers.removeAll();
  let provider = null;
  if (type === 'OpenStreetMap') {
    provider = new Cesium.UrlTemplateImageryProvider({
      url: 'https://a.tile.openstreetmap.org/{z}/{x}/{y}.png',
      credit: '© OpenStreetMap contributors'
    });
  } else if (type === 'Esri') {
    provider = new Cesium.UrlTemplateImageryProvider({
      url: 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
      credit: 'Esri'
    });
  } else if (type === 'StamenToner') {
    provider = new Cesium.UrlTemplateImageryProvider({
      url: 'https://stamen-tiles.a.ssl.fastly.net/toner/{z}/{x}/{y}.png',
      credit: 'Stamen'
    });
  } else if (type === 'None') {
    // 不添加任何底图
    return;
  }

  if (provider) {
    viewer.imageryLayers.addImageryProvider(provider);
  }
}

// 页面初始化时默认加载地图贴图
setBaseMap('OpenStreetMap');


