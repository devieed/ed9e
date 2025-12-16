System.register("chunks:///_virtual/en.ts",["cc"],(function(e){var n;return{setters:[function(e){n=e.cclegacy}],execute:function(){n._RF.push({},"0eed7sGB5VKPq8aqRJYmWA3","en",void 0);var a=window,t=e("languages",{offlineRewardPanel:{title:"offline reward",double:"double"},gamePanel:{freeGold:"free gold",shortGold:"You dont't have enough coins"},settingPanel:{title:"setting",languageChange:"switch the language"}});a.languages||(a.languages={}),a.languages.en=t,n._RF.pop()}}}));

System.register("chunks:///_virtual/resources",["./en.ts","./zh.ts"],(function(){return{setters:[null,null],execute:function(){}}}));

System.register("chunks:///_virtual/zh.ts",["cc"],(function(e){var a;return{setters:[function(e){a=e.cclegacy}],execute:function(){a._RF.push({},"45b76p0KrFDf5kR4AmZWDHr","zh",void 0);var n=window,t=e("languages",{offlineRewardPanel:{title:"离 线 奖 励",double:"翻倍"},gamePanel:{freeGold:"免费金币",shortGold:"金币不足"},settingPanel:{title:"设置",languageChange:"切换语言"}});n.languages||(n.languages={}),n.languages.zh=t,a._RF.pop()}}}));

(function(r) {
  r('virtual:///prerequisite-imports/resources', 'chunks:///_virtual/resources'); 
})(function(mid, cid) {
    System.register(mid, [cid], function (_export, _context) {
    return {
        setters: [function(_m) {
            var _exportObj = {};

            for (var _key in _m) {
              if (_key !== "default" && _key !== "__esModule") _exportObj[_key] = _m[_key];
            }
      
            _export(_exportObj);
        }],
        execute: function () { }
    };
    });
});