# How to Make Tables Sortable in Obsidian

You have **3 options** to make the Quick Links table sortable by clicking headers:

---

## ✅ OPTION 1: Install Dataview Plugin (EASIEST & RECOMMENDED)

**Steps:**
1. Open Obsidian Settings (⚙️ gear icon, bottom left)
2. Click **Community plugins** in left sidebar
3. If needed, click **Turn on community plugins**
4. Click **Browse** button
5. Search for "**Dataview**"
6. Click **Install**
7. Click **Enable**
8. Close Settings

**Then:**
- Open the file: `README-SORTABLE-DATAVIEW.md`
- Click any column header to sort!
- Works immediately, no coding needed

**Pros:**
- ✅ No coding required
- ✅ Click headers to sort instantly
- ✅ Sorts numbers and text correctly
- ✅ Widely used plugin (very stable)

**Cons:**
- Different syntax (uses Dataview query blocks)
- Need to use the alternate README file

---

## OPTION 2: Install Custom JavaScript (ADVANCED)

**Requirements:**
- Install "Custom JS" or "Templater" plugin first

**Steps:**
1. Install **Custom JS** plugin from Community Plugins
2. Enable it in Settings
3. Go to Settings > Custom JS
4. Set snippets folder: `.obsidian/snippets`
5. Reload Obsidian

**Then:**
- The sortable-tables.js file is already in place
- Click any table header to sort
- Works on ALL markdown tables

**Pros:**
- ✅ Works on regular markdown tables (README.md)
- ✅ No need to change syntax
- ✅ Applies to all tables automatically

**Cons:**
- Requires Custom JS plugin
- More technical setup

---

## OPTION 3: Enable CSS Snippet (VISUAL ONLY)

**Steps:**
1. Open Obsidian Settings
2. Go to **Appearance** > **CSS snippets**
3. Click folder icon to open snippets folder
4. The file `sortable-tables.css` is already there
5. Back in Obsidian, click refresh icon
6. Toggle on `sortable-tables`

**Then:**
- Table headers will LOOK clickable (cursor changes)
- Headers show sort arrows: ⇅ ▲ ▼
- But won't actually sort (needs JavaScript)

**Pros:**
- ✅ Makes tables look better
- ✅ Easy to enable

**Cons:**
- Doesn't actually sort (visual only)
- Needs Option 1 or 2 for actual sorting

---

## 🎯 RECOMMENDED SETUP

**For Most Users:**
1. Install **Dataview** plugin (Option 1)
2. Use `README-SORTABLE-DATAVIEW.md` for sortable table
3. Keep `README.md` for simple reference

**For Advanced Users:**
1. Install **Custom JS** plugin
2. Enable `sortable-tables.js` snippet
3. Enable `sortable-tables.css` snippet
4. All tables in vault become sortable

---

## Quick Comparison

| Feature | Dataview | Custom JS | CSS Only |
|---------|----------|-----------|----------|
| Easy Setup | ✅ Very Easy | ⚠️ Advanced | ✅ Easy |
| Click to Sort | ✅ Yes | ✅ Yes | ❌ No |
| Works on README.md | ❌ No | ✅ Yes | ❌ No |
| Coding Required | ❌ No | ⚠️ Yes | ❌ No |
| **Recommended** | ✅ **YES** | For Power Users | No (visual only) |

---

## Files Created

1. `README-SORTABLE-DATAVIEW.md` - Dataview version with click-to-sort
2. `.obsidian/snippets/sortable-tables.js` - JavaScript for sorting
3. `.obsidian/snippets/sortable-tables.css` - Visual styling for tables
4. `HOW-TO-SORT-TABLES.md` - This instruction file

---

## Need Help?

**To test if it's working:**
1. Use Option 1 (Dataview)
2. Open `README-SORTABLE-DATAVIEW.md`
3. Click "Ideas Count" header
4. Table should re-sort by number of ideas

**If not working:**
- Make sure Dataview plugin is enabled
- Try closing and reopening the file
- Check that Community Plugins are turned on
