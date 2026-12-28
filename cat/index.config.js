var __defProp = Object.defineProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __toCommonJS = (mod) => {
  var target = {};
  __defProp(target, "__esModule", { value: true });
  for (var key in mod) __defProp(target, key, { get: () => mod[key], enumerable: true });
  return target;
};

// src/index.config.js
var index_config_exports = {};
__export(index_config_exports, {
  default: () => index_config_default
});
module.exports = __toCommonJS(index_config_exports);
var index_config_default = {
  sites: {
    list: []
  },
  pans: {
    list: []
  },
  alist: [],
  color: []
};
