[h: snow = ""]
[h: sto = ""]
[h, if(ok), code: {
  [h: snow = getLibProperty("sndNow", "Lib:ShadowOfMars")]
  [h: sto = getLibProperty("sndTo", "Lib:ShadowOfMars")]
};{}]
[h, if(snow != ""), code: {[h, macro("sndplay@lib:net.shadowofmars.lore"): json.set("{}", "k", "amb", "f", snow, "to", sto)]};{}]
