(function () {
    if (!app.project) { alert('Open a project first.'); return; }
    var p = app.project, root = p.rootFolder, items = [], i;
    for (i = 1; i <= p.numItems; i++) {
        var item = p.item(i);
        if (item.parentFolder === root && (item instanceof CompItem || item instanceof FootageItem)) items.push(item);
    }
    if (!items.length) { alert('No root-level footage or compositions.'); return; }
    function folder(name) {
        for (var j=1;j<=p.numItems;j++) { var x=p.item(j); if(x instanceof FolderItem && x.parentFolder===root && x.name===name) return x; }
        return p.items.addFolder(name);
    }
    app.beginUndoGroup('Organize project');
    try {
        var comps = folder('Compositions'), footage = folder('Footage');
        for (i=0;i<items.length;i++) items[i].parentFolder = items[i] instanceof CompItem ? comps : footage;
    } finally { app.endUndoGroup(); }
})();
