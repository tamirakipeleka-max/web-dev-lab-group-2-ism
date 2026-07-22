/**
 * Student Records Portal — shared front-end behaviour.
 * Loaded on every page via {% static 'portal/js/script.js' %} in base.html.
 * No framework, no build step — plain DOM APIs so it's easy to read/teach.
 */
document.addEventListener('DOMContentLoaded', function () {

    /* ---- Mobile sidebar toggle ------------------------------------- */
    var menuBtn = document.getElementById('menuToggle');
    var sidebar = document.querySelector('.sidebar');
    if (menuBtn && sidebar) {
        menuBtn.addEventListener('click', function () {
            sidebar.classList.toggle('is-open');
        });
    }

    /* ---- Settings page: clickable toggle switches ------------------- */
    document.querySelectorAll('.toggle').forEach(function (toggle) {
        toggle.addEventListener('click', function () {
            toggle.classList.toggle('is-on');
        });
    });

    /* ---- Live client-side filter for any table with data-filterable -
       Type in the box above a table and rows are shown/hidden by
       matching text content. Purely a UX nicety layered on top of the
       server-rendered table — the data itself still comes from Django. */
    document.querySelectorAll('[data-table-filter]').forEach(function (input) {
        var targetId = input.getAttribute('data-table-filter');
        var table = document.getElementById(targetId);
        if (!table) return;
        input.addEventListener('input', function () {
            var query = input.value.trim().toLowerCase();
            table.querySelectorAll('tbody tr').forEach(function (row) {
                var match = row.textContent.toLowerCase().indexOf(query) !== -1;
                row.style.display = match ? '' : 'none';
            });
        });
    });

});
