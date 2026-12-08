(function (root, factory) {
  var api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.InnovationUrlState = api;
})(typeof window !== "undefined" ? window : globalThis, function () {
  "use strict";

  function parse(search) {
    var params = new URLSearchParams(search || "");
    var view = params.get("view");
    return {
      view: ["records", "opportunities", "pilot"].indexOf(view) !== -1 ? view : "records",
      q: params.get("q") || "",
      direction: params.get("direction") || "",
      year: params.get("year") || "",
      strength: params.get("strength") || "",
      flag: params.get("flag") || "",
      paper: params.get("paper") || "",
      page: Math.max(1, Number(params.get("page")) || 1)
    };
  }

  function serialize(state) {
    var params = new URLSearchParams();
    [["view", state.view, "records"], ["q", state.q, ""], ["direction", state.direction, ""],
      ["year", state.year, ""], ["strength", state.strength, ""], ["flag", state.flag, ""],
      ["paper", state.view === "records" ? state.paper : "", ""], ["page", state.page > 1 ? String(state.page) : "", ""]]
      .forEach(function (entry) {
        if (entry[1] && entry[1] !== entry[2]) params.set(entry[0], entry[1]);
      });
    return params.toString();
  }

  return { parse: parse, serialize: serialize };
});
