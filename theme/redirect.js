// Old PmWiki addresses: /pmwiki.php?n=Main.DUK, /?n=News.News, /Main/DUK
const oldName = new URLSearchParams(location.search).get("n");
const oldPath = oldName ? "/" + oldName.replace(".", "/") : location.pathname;
const newPath = oldPath.replace(/^\/Main(\/|$)/, "/").replace(/^\/HomePage$/, "/");
if (oldName || newPath !== location.pathname) location.replace(newPath);
