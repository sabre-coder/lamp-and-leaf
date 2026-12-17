"""Lamp & Leaf. Original monochrome symbols in a 32-unit square. MIT."""
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

HERE = Path(__file__).resolve().parent
PACK = {"schema_version": 1, "id": "zen-lamp-and-leaf", "name": "Lamp & Leaf",
        "version": "1.0.0", "author": "sabre-coder", "color": False}
ART = {}


def line(d, width=2.6):
    return f'<path d="{d}" stroke-width="{width}"/>'


def ink(d):
    return f'<path d="{d}" stroke="none" fill="#000" fill-rule="evenodd"/>'


def disc(x, y, r=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" stroke="none" fill="#000"/>'


def ring(x=16, y=16, r=12):
    return f'<circle cx="{x}" cy="{y}" r="{r}"/>'


def draw(names, *pieces):
    for name in names.split():
        if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_\-.]{0,127}', name) or name in ART:
            raise ValueError(name)
        ART[name] = ''.join(pieces)


# Books, shelves & navigation. Keep the gaps between leaves transparent.
open_pages = line('M16 9Q11 5 3 6V25Q11 24 16 28Q21 24 29 25V6Q21 5 16 9V28')
draw('book.opened book_open tab_continue settings_book_open_variant', open_pages,
     line('M7 12L11 13M7 17L11 18M21 13L25 12M21 18L25 17', 2))
cover = line('M26 4H10Q6 4 6 8V25Q6 28 10 28H26M6 25Q6 22 10 22H26V4M24 23V27')
draw('book_closed tab_books settings_book_outline', cover, line('M11 5V21M16 10H21'))
draw('settings_book_check', cover, line('M11 13L15 17L22 9'))
draw('library bookshelf settings_bookshelf', line('M3 28H29M5 23V7H10V23M15 23V4M20 7L27 23', 3),
     line('M4 12H10M23 15L26 14', 2))
draw('tab_series settings_book_multiple_outline', line('M4 11L16 4L28 11L16 18ZM4 17L16 24L28 17M7 24L16 29L25 24'),
     ink('M10 11L16 8L22 11L16 14Z'))
draw('tab_collections', line('M4 5H14V16L9 13L4 16ZM19 5H28V16L23.5 13L19 16ZM4 22H28M4 28H20'))
draw('tab_authors settings_account_outline avatar', ring(16,10,6),
     line('M4 28V26Q5 20 16 20Q27 20 28 26V28Z'), ink('M12 20H20L16 25Z'))
draw('tab_to_be_read', line('M5 4H19V24L12 20L5 24ZM25 11V25M18 18H29'))
draw('tab_manga', line('M3 5H29V23H17L10 29V23H3Z'), ink('M15 7H20L16 13H21L11 22L14 16H10Z'))
draw('tab_news', line('M8 26H26Q29 26 29 23V5H8V23Q8 26 5 26Q3 26 3 23V11M13 20H24M21 11H24M21 15H24',2.4),
     ink('M12 9H18V17H12Z'))
draw('archive settings_archive_outline', line('M3 5H29V11H3ZM6 11V25L8 27H24L26 25V11M13 17H19'))
draw('folder tab_folder settings_folder_outline', line('M3 26V6H13L17 10H27L29 12V26ZM4 15H28'))
draw('tab_filebrowser appbar.filebrowser quick_filebrowser folder_open settings_folder_open_outline',
     line('M3 24V5H12L16 9H26V13M3 26L8 14H29L24 26Z'))
draw('homescreen home settings_home_variant', line('M3 15L16 4L29 15M6 13V27H13V19H19V27H26V13'),
     ink('M16 9L19 12L16 15L13 12Z'))
draw('tab_history history settings_history', line('M4 14A12 12 0 1 1 7 24M3 7L4 15L11 13M16 10V17L21 20'))
draw('recent time settings_clock_outline', ring(), line('M16 8V16L22 20'), disc(16,16))
draw('tab_left chevron.left settings_chevron_left', line('M21 5L10 16L21 27',3.4))
draw('tab_right chevron.right settings_chevron_right', line('M11 5L22 16L11 27',3.4))
draw('tab_exit exit quick_exit', line('M16 4H7L5 6V26L7 28H16M13 16H29M23 10L29 16L23 22'))
draw('tab_stats tab_stats.2 tab_stats.old', line('M3 28H29'), ink('M5 24V16H10V24ZM14 24V10H19V24ZM23 24V4H28V24Z'))
draw('tab_tags settings_tag settings_tag_outline',line('M3 4H15L29 18L18 29L3 14Z'),ring(10,10,2))
draw('tab_tools appbar.tools settings_tools utility', line('M12 16A9 9 0 0 1 22 4L17 10L22 15L28 9A9 9 0 0 1 17 21L9 29L3 23Z'),disc(9,23,1.5))
draw('tab_translate lookup.translate settings_translate',line('M3 8H19M11 4V8M16 8Q14 17 4 22M7 12L14 19M15 28L22 12L29 28M18 23H26',2.45))
star = 'M16 3L20 11L29 12L22 19L24 28L16 24L8 28L10 19L3 12L12 11Z'
draw('tab_favorites star star.empty settings_star_outline',line(star))
draw('star.filled star.full settings_star',ink(star),line(star,1.6))

# Reading and annotation.
flag = 'M7 4H25V28L16 22L7 28Z'
draw('bookmark_outline', line(flag))
draw('bookmark', ink(flag), line(flag,1.6))
draw('bookmark_remove', line(flag), line('M12 13H20',3))
draw('pin',line('M9 4H23M11 4V13L6 19H26L21 13V4M16 19V28'),ink('M11 5H21V9H11Z'))
draw('pin_remove',line('M8 4H18M10 4V13L5 19H23L18 13V4M14 19V28M23 10H29'))
draw('return coll_back',line('M12 7L3 15L12 23M4 15H22Q28 15 28 21V25',3))
draw('return_old',line('M11 9L4 16L11 23M5 16H28V7',3))
draw('toc settings_view_list_outline settings_format_list_bulleted',line('M12 7H28M12 16H24M12 25H28'),
     *[disc(5,y,2.3) for y in (7,16,25)])
draw('grid settings_grid_large settings_view_grid_outline',line('M4 4H13V13H4ZM19 4H28V13H19ZM4 19H13V28H4ZM19 19H28V28H19Z'))
draw('grid_slide',line('M4 4H13V11H4ZM19 4H28V11H19ZM4 17H13V24H4ZM19 17H28V24H19ZM11 29H21',2.4))
draw('coverflow view_carousel_outline',line('M9 4H23V28H9ZM4 8V24M28 8V24M14 10H18'))
sheet = line('M6 3H19L26 10V29H6ZM19 3V10H26')
draw('document settings_file_document_outline',sheet,line('M11 15H21M11 21H18'))
draw('page settings_file_outline',sheet)
draw('footnote',line('M5 5H27M5 11H15M5 21H27M5 27H21M23 9V17M19 13H27'))
draw('fullscreen',line('M4 12V4H12M20 4H28V12M28 20V28H20M12 28H4V20',3))
draw('fullscreen_exit',line('M12 4V12H4M28 12H20V4M20 28V20H28M4 20H12V28',3))
draw('annotations annotations_viewer',line('M3 5H29V23H17L10 29V23H3ZM9 11H23M9 17H18'))
draw('profiles',ring(12,10,5),line('M3 27Q3 19 12 19Q21 19 21 27ZM22 5Q30 10 22 15M24 20Q29 22 29 27'))
draw('tab_vocab lookup.vocab lookup_vocab',line('M4 6H28V26H4ZM9 6V26M14 20L18.5 11L23 20M16 17H21',2.4))
draw('lookup.vocab_remove lookup_vocab_remove',line('M4 6H28V26H4ZM9 6V26M15 16H23'))
draw('lookup.dictionary lookup_dictionary',cover,line('M11 17L16 8L21 17M13 14H19',2.3))
draw('lookup.highlight lookup_highlight',line('M6 17L20 3L28 11L14 25ZM4 24L8 20M15 9L22 16M4 29H24'))
draw('edit settings_pencil_outline settings_draw_pen',line('M6 19L22 3L29 10L13 26L4 28ZM17 8L24 15M6 19L13 26'),disc(6,26))
lens = ring(13,13,9.5)+line('M20 20L28 28',3.5)
draw('quick_search search appbar.search lookup.search lookup_search settings_magnify',lens)
draw('zoom_in',lens,line('M9 13H17M13 9V17'))
draw('zoom_out',lens,line('M9 13H17'))
moon = line('M26 21A12 12 0 1 1 13 4A12 12 0 0 0 26 21Z')
draw('moon_outline quick_nightmode settings_weather_night',moon,ink('M23 3L24.5 8L29 10L24.5 12L23 17L21 12L17 10L21 8Z'))
draw('sleep quick_sleep settings_sleep',moon,line('M20 5H27L20 13H27',2.2))

# Device indicators. Battery interiors use the same scale for every state.
cell = line('M3 9H26V23H3ZM29 14V18')
draw('battery_empty',cell)
for state, end in [('low',9),('half',15),('high',20),('full',23)]:
    names = 'battery_'+state
    if state == 'high':
        names += ' battery quick_battery settings_battery_70'
    draw(names,cell,ink(f'M6 12H{end}V20H6Z'))
draw('battery_charging',cell,ink('M15 11H20L16 15H21L13 22L14 17H9Z'))
draw('lightning settings_flash settings_lightning_bolt',line('M19 3L5 19H14L12 29L27 12H18Z'))
rays = line('M16 3V6M16 26V29M3 16H6M26 16H29M7 7L9 9M25 7L23 9M7 25L9 23M25 25L23 23')
draw('sun brightness settings_weather_sunny',ring(16,16,5.5),rays)
draw('warmth settings_thermometer_lines',line('M9 18V7A4 4 0 0 1 17 7V18A6 6 0 1 1 9 18ZM23 8H28M23 14H26M23 20H28'),disc(13,22,2.5))
draw('lightbulb',line('M12 21Q12 19 9 16C5 11 7 4 16 4C25 4 27 11 23 16Q20 19 20 21ZM13 26H19M16 21V14M13 12L16 15L19 12'),
     disc(16,28,1.6))
draw('bell',line('M4 23Q7 21 7 15A9 9 0 1 1 25 15Q25 21 28 23ZM16 4V6M13 27Q16 30 19 27'))
draw('bell_off',line('M5 5L28 28M8 11Q7 20 4 23H18M13 7Q24 4 25 18M13 27Q15 29 18 28'))
draw('timer',ring(16,18,10.5),line('M12 3H20M16 4V7M24 10L27 7M16 18L21 13'),disc(16,18))
draw('usb quick_usb',line('M16 26V6M16 21L8 16V12M16 17L24 12V9',2.4),
     ink('M11 9L16 2L21 9ZM21 6H27V12H21Z'),disc(8,12,2.7),disc(16,26,3))
draw('quick_bluetooth settings_bluetooth',line('M7 8L23 22L14 29V3L23 10L7 24'))
draw('network quick_wifi wifi settings_wifi',line('M3 10Q16 0 29 10M7 16Q16 9 25 16M11 21Q16 17 21 21',3),disc(16,26,2.5))
draw('settings_wifi_off',line('M4 4L28 28M11 7Q20 4 29 11M17 13Q21 13 25 16M6 15L9 14M11 21Q15 18 18 20'),disc(16,26,2.5))
draw('database',line('M5 9C5 2 27 2 27 9S5 16 5 9V23C5 30 27 30 27 23V9M5 16C5 23 27 23 27 16'))
draw('cpu settings_chip settings_memory',line('M7 7H25V25H7ZM12 3V7M20 3V7M12 25V29M20 25V29M3 12H7M3 20H7M25 12H29M25 20H29'),
     ink('M12 12H20V20H12Z'))
draw('backup settings_backup_restore',line('M6 25C1 23 2 15 7 14C6 1 24 1 24 13C31 13 31 24 26 25M10 20L16 14L22 20M16 15V28'))
draw('quick_cloud cloud',line('M10 25C0 25 1 14 7 14C6 1 24 1 24 13C31 13 32 25 23 25Z'))
draw('restart quick_restart settings_restart',line('M9 7A12 12 0 1 0 23 7M16 3V15',3.2))
draw('quick_sync refresh settings_sync settings_refresh',line('M5 13A11 11 0 0 1 26 11M20 11H27V4M27 19A11 11 0 0 1 6 21M12 21H5V28'))
draw('quick_lockdown settings_lock',line('M5 14H27V28H5ZM10 14V9A6 6 0 1 1 22 9V14M16 20V23'),disc(16,20))
draw('quick_rotate appbar.rotation',line('M7 16L16 7L25 16L16 25ZM4 11A13 13 0 0 1 15 3M3 6V12H9M28 21A13 13 0 0 1 17 29M29 26V20H23',2.25))
draw('quick_screenshot scan',line('M3 10V4H10M22 4H29V10M3 22V28H10M22 28H29V22'),ring(16,16,6))
draw('quick_streak flame',line('M12 27C2 23 6 11 11 9Q10 13 13 15Q19 10 16 3C29 11 29 24 20 28Q21 22 16 19Q12 22 12 27Z'))
draw('calendar quick_stats_calendar settings_calendar_month_outline date',line('M4 8H28V28H4ZM4 14H28M10 4V10M22 4V10M10 20H14M20 20H22'))
draw('quick_stats_progress',ring(),ink('M16 7A9 9 0 1 1 7 16H16Z'))
draw('quick_aa appbar.textsize font fonts',line('M3 25L10 6H13L20 25M6 19H17M20 25L25 13L29 25M22 22H27'))
draw('quick_connections share',ring(7,16,3.5),ring(24,7,3.5),ring(24,25,3.5),line('M11 14L20 9M11 18L20 23'))
draw('quick_quickrss',line('M5 5A22 22 0 0 1 27 27M5 13A14 14 0 0 1 19 27',3.7),disc(8,24,3.5))
draw('quick_puzzle plugin',line('M4 6H12C9 0 21 0 18 6H25V14C31 11 31 23 25 20V27H18C21 21 9 21 12 27H4V19C10 22 10 11 4 14Z',2.3))
draw('quick_chess',line('M13 5H19M16 3V9M10 21L6 10L16 14L26 10L22 21ZM10 21L6 28H26L22 21'))
draw('quick_crossword',line('M4 4H28V28H4ZM12 4V28M20 4V28M4 12H28M4 20H28',2),
     ink('M12 4H20V12H12ZM4 20H12V28H4ZM20 20H28V28H20Z'))

# Small control marks, layout and app bars.
draw('checkmark check settings_check',line('M4 17L12 25L28 7',3.7))
draw('clear close cancel close_light',line('M6 6L26 26M6 26L26 6',3.15))
draw('more_vertical',*[disc(16,y,2.6) for y in (6,16,26)])
draw('settings_dots_horizontal',*[disc(x,16,2.6) for x in (6,16,26)])
draw('appbar.menu app_menu settings_menu',line('M4 7H28M4 16H28M4 25H28',3.1))
draw('chevron.up large_chevron_up',line('M5 21L16 10L27 21',3.4))
draw('skip_left chevron.first',line('M5 6V26M25 6L14 16L25 26',3.3))
draw('skip_right chevron.last',line('M27 6V26M7 6L18 16L7 26',3.3))
draw('plus',line('M4 16H28M16 4V28',3.5))
draw('move.down',line('M16 4V28M6 18L16 28L26 18',3))
draw('move.up',line('M16 28V4M6 14L16 4L26 14',3))
draw('download downloads settings_download',line('M16 3V20M9 13L16 20L23 13M4 21V28H28V21',3))
draw('upload',line('M16 20V3M9 10L16 3L23 10M4 21V28H28V21',3))
draw('settings_play',ink('M7 4V28L28 16Z'))
draw('settings_pause',ink('M6 5H13V27H6ZM19 5H26V27H19Z'))
draw('info notice-info details',ring(),line('M13 15H16V23M13 23H19'),disc(16,9,1.9))
draw('notice-warning',line('M16 4L29 27H3ZM16 12V17'),disc(16,22))
draw('notice-question',ring(),line('M11 13A5 4.5 0 1 1 17 17Q16 17 16 18'),disc(16,23))
draw('trash settings_delete_outline',line('M4 8H28M7 8L9 28H23L25 8M12 8V4H20V8M13 14L14 22M19 14L18 22'))
draw('filter',line('M3 5H29L19 17V25L13 29V17Z'))
draw('tuning controls quicksettings appbar.settings settings settings_cog tab_fm_settings',
     line('M4 7H8M14 7H28M4 16H17M23 16H28M4 25H8M14 25H28'),
     ring(11,7,3),ring(20,16,3),ring(11,25,3))
draw('appbar.navigation compass',ring(),line('M19 19L10 22L13 13L22 10Z'),ink('M13 13L22 10L19 19Z'))
draw('appbar.contrast',ring(),ink('M16 4A12 12 0 0 1 16 28Z'))
draw('appbar.crop',line('M3 8H24V29M8 3V24H29M13 19L28 4'))
draw('appbar.pagefit',line('M7 10V4H25V10M7 22V28H25V22M4 16H28M4 16L9 12M4 16L9 20M28 16L23 12M28 16L23 20',2.4))
draw('appbar.pageview',line('M8 3H24V29H8ZM13 9H19M13 15H19M13 21H16'))
draw('appbar.typeset',line('M4 4H28V10M4 4V10M16 4V28M9 28H23',3))
draw('column.one',line('M5 5H27V27H5Z'))
draw('column.two',line('M3 5H13V27H3ZM19 5H29V27H19Z'))
draw('column.three',line('M3 5H9V27H3ZM13 5H19V27H13ZM23 5H29V27H23Z',2.1))
for align,short in [('left','M4 12H18M4 26H22'),('center','M9 12H23M7 26H25'),
                    ('right','M14 12H28M10 26H28'),('justify','M4 12H28M4 26H28')]:
    draw('align.'+align,line('M4 5H28M4 19H28'+short,2.9))
draw('external_link',line('M14 6H5V27H26V18M15 17L28 4M18 4H28V14'))
draw('gallery wallpaper settings_wallpaper',line('M3 5H29V27H3ZM4 23L12 15L18 21L22 17L28 23'),disc(21,11,2.5))
draw('paint_palette settings_palette',line('M17 4C1 4 0 22 10 27C19 31 21 26 18 22C15 18 22 19 25 18C33 16 27 4 17 4Z'),
     *[disc(x,y,1.9) for x,y in [(9,17),(13,11),(21,11)]])
draw('app_launcher settings_dots_grid',*[disc(x,y,2.8) for x in (6,16,26) for y in (6,16,26)])
draw('tablet',line('M6 3H26V29H6Z'),disc(16,24))
draw('globe browser',ring(),line('M4 16H28M16 4C9 11 9 21 16 28C23 21 23 11 16 4Z'))
draw('clipboard settings_content_paste',line('M10 7H5V28H27V7H22M11 4H21V10H11ZM11 16H21M11 22H18'))

# Two extra choices in the icon picker.
draw('reading_lamp',line('M3 16L7 5H21L25 16ZM14 16V27M7 28H21M23 17V22'),disc(23,23))
draw('leaf',line('M7 24Q4 10 16 9Q23 8 28 3Q29 26 12 25L7 24ZM4 28L20 14M13 20H20'))


def images():
    licence = (HERE/'LICENSE').read_text(encoding='utf-8').strip()
    if '--' in licence:
        raise ValueError('Invalid XML comment')
    head = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32" '
            'fill="none" stroke="#000" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">')
    for name, content in sorted(ART.items()):
        yield name+'.svg', (head+content+'<!--\n'+licence+'\n--></svg>\n').encode()


def build(destination):
    metadata = (json.dumps(PACK, indent=2)+'\n').encode()
    with ZipFile(destination, 'w') as archive:
        for filename, data in [('pack.json',metadata), *images()]:
            entry = ZipInfo(PACK['id']+'/'+filename, (2026, 12, 17, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)


if __name__ == '__main__':
    dist = HERE/'dist'
    dist.mkdir(exist_ok=True)
    path = dist/(PACK['id']+'.zip')
    build(path)
    print(len(ART), 'icons with', len(set(ART.values())), 'distinct drawings in', path.name)
