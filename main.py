@namespace
class SpriteKind:
    coin = SpriteKind.create()

def on_overlap_tile(sprite, location):
    game.show_long_text("hm good here you are hM? find dog you must go johnny feild hm? ",
        DialogLayout.BOTTOM)
    music.play(music.melody_playable(music.magic_wand),
        music.PlaybackMode.UNTIL_DONE)
    tiles.set_current_tilemap(tilemap("""
        level6
        """))
    animation.run_movement_animation(Jackson,
        animation.animation_presets(animation.fly_to_center),
        2000,
        False)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        bob gramps1
        """),
    on_overlap_tile)

def on_overlap_tile2(sprite2, location2):
    game.show_long_text(" oh hello there am bob... oh you trying to find your dog here are five johnny coins good luck and be careful of the spikes...Adios",
        DialogLayout.BOTTOM)
    info.change_score_by(5)
    tiles.set_tile_at(location2, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        bob2
        """),
    on_overlap_tile2)

def on_overlap_tile3(sprite3, location3):
    game.splash("oh crud its fake Noodles ITS TELEPORTING US ")
    game.show_long_text("teleporting in 3...2....9 GO", DialogLayout.FULL)
    Jackson.ay = 500
    tiles.set_current_tilemap(tilemap("""
        LAVA POOL LAKE
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        fake
        """),
    on_overlap_tile3)

def on_overlap_tile4(sprite4, location4):
    game.show_long_text(" oh..hello btw am sad since I own the Johnny IRS a lot and king johnny is here... adios",
        DialogLayout.BOTTOM)
    tiles.set_tile_at(location4, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        bob4
        """),
    on_overlap_tile4)

def on_overlap_tile5(sprite5, location5):
    Jackson.ay = 500
    tiles.set_current_tilemap(tilemap("""
        GRAMPS DOMAIN
        """))
    game.show_long_text("HMM found me you have hm Johnny John cave LAVA LAKE beaten them HM? BUT DOMAIN YOU BEAT HMM?",
        DialogLayout.BOTTOM)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        bob gramps2
        """),
    on_overlap_tile5)

def on_overlap_tile6(sprite6, location6):
    info.change_life_by(-0.1)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile24
        """),
    on_overlap_tile6)

def on_overlap_tile7(sprite7, location7):
    info.change_life_by(-0.1)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile13
        """),
    on_overlap_tile7)

def on_a_pressed():
    global jump
    if Jackson.is_hitting_tile(CollisionDirection.BOTTOM):
        Jackson.vy = -175
        jump = True
    elif jump == True:
        Jackson.vy = -150
        jump = False
    animation.run_image_animation(Jackson,
        [img("""
                ..............................
                ..............................
                ..............................
                ..............................
                ......fffffffffffffffffff.....
                ......f.................f.....
                ......f.................f.....
                ......f.................f.....
                ......f.................f.....
                ......f....f.......f....f.....
                ......f.................f.....
                ......f.................f.....
                ......f..............f..f.....
                ......f..f...........f..f.....
                ......f..f...........f..f.....
                ......f..fffffffffffff..f.....
                ......f.................f.....
                ......f.................f.....
                ......fffffffffffffffffff.....
                ...............f..............
                ..........f....f..............
                ..........fff..f..............
                ............ffffff............
                ...............f..f...........
                ...............f...f..........
                ...............f....f.........
                ...............f..............
                ...............f..............
                .............fffff............
                .............f...f............
                .............f...f............
                .................f............
                ..............................
                ..............................
                ..............................
                """),
            img("""
                ..............................
                ..............................
                ..............................
                ..............................
                ......fffffffffffffffffff.....
                ......f.................f.....
                ......f.................f.....
                ......f.................f.....
                ......f.................f.....
                ......f....f.......f....f.....
                ......f.................f.....
                ......f.................f.....
                ......f..............f..f.....
                ......f..f...........f..f.....
                ......f..f...........f..f.....
                ......f..fffffffffffff..f.....
                ......f.................f.....
                ......f.................f.....
                ......fffffffffffffffffff.....
                ...............f..............
                ..........f....f..............
                ..........fff..f..............
                ............fffffff...........
                ...............f..f...........
                ...............f..f...........
                ...............f..f...........
                ...............f..............
                ...............f..............
                .............fffff............
                ............f.....f...........
                ...........f.......f..........
                ..............................
                ..............................
                ..............................
                ..............................
                """),
            img("""
                ..............................
                ..............................
                ..............................
                ..............................
                ......fffffffffffffffffff.....
                ......f.................f.....
                ......f.................f.....
                ......f.................f.....
                ......f.................f.....
                ......f....f.......f....f.....
                ......f.................f.....
                ......f.................f.....
                ......f..f...........f..f.....
                ......f..f...........f..f.....
                ......f..f...........f..f.....
                ......f..fffffffffffff..f.....
                ......f.................f.....
                ......f.................f.....
                ......fffffffffffffffffff.....
                ...............f..............
                ...............f..............
                ...............f..............
                ..........ffffffffffff........
                ...............f..............
                ...............f..............
                ...............f..............
                ...............f..............
                ...............f..............
                ...............f..............
                ..............fff.............
                .............ff.ff............
                .............f...f............
                ..............................
                ..............................
                ..............................
                """)],
        100,
        False)
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_overlap_tile8(sprite8, location8):
    info.change_life_by(-5)
    tiles.set_tile_at(location8, assets.tile("""
        myTile28
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        knighty
        """),
    on_overlap_tile8)

def on_overlap_tile9(sprite9, location9):
    game.show_long_text("HAHAHA HEHEHA I AM THE STRONG THE MIGHTY THE VERY STRONG MAN KING JOHNNY..you want dog no thank you..wait whats that is that a gu-tter HEY HEY STOP. FINE HAVE YOUR DOG BACK....",
        DialogLayout.FULL)
    game.game_over(True)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile12
        """),
    on_overlap_tile9)

def on_overlap_tile10(sprite10, location10):
    info.change_life_by(-0.1)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile18
        """),
    on_overlap_tile10)

def on_overlap_tile11(sprite11, location11):
    info.change_score_by(1)
    tiles.set_tile_at(location11, assets.tile("""
        myTile28
        """))
    music.play(music.melody_playable(music.ba_ding),
        music.PlaybackMode.IN_BACKGROUND)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        coin cave
        """),
    on_overlap_tile11)

def on_overlap_tile12(sprite12, location12):
    info.change_life_by(-9)
    tiles.set_tile_at(location12, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        royal knight
        """),
    on_overlap_tile12)

def on_overlap_tile13(sprite13, location13):
    game.show_long_text(" AAAA OBAMA?....oh never mind it dark be careful of the knights btw can you see if gramps is fine he ran away and be careful of the flying spikes and follow the light...Adios",
        DialogLayout.BOTTOM)
    tiles.set_tile_at(location13, assets.tile("""
        myTile28
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        bob3
        """),
    on_overlap_tile13)

def on_on_score():
    game.show_long_text("HOW IN THE WORLD DID YOU GET 100 COINS TELL ME YOUR A GOD",
        DialogLayout.FULL)
info.on_score(100, on_on_score)

def on_overlap_tile14(sprite14, location14):
    info.change_life_by(-0.1)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile20
        """),
    on_overlap_tile14)

def on_overlap_tile15(sprite15, location15):
    info.change_life_by(-5)
    tiles.set_tile_at(location15, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        knighty0
        """),
    on_overlap_tile15)

def on_overlap_tile16(sprite16, location16):
    game.show_long_text(" oh hello there again good luck on finding your dog and be careful of the lava dudes and the jumps here are hard btw my gramps might be here..Adios",
        DialogLayout.BOTTOM)
    tiles.set_tile_at(location16, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        bob
        """),
    on_overlap_tile16)

def on_overlap_tile17(sprite17, location17):
    info.change_life_by(-4)
    tiles.set_tile_at(location17, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile5
        """),
    on_overlap_tile17)

def on_on_score2():
    game.show_long_text("yo you got 50 coins nice your cool", DialogLayout.FULL)
info.on_score(50, on_on_score2)

def on_overlap_tile18(sprite18, location18):
    Jackson.ay = 500
    tiles.set_current_tilemap(tilemap("""
        level0
        """))
    game.show_long_text("HMMM? good here you are hmm? go you must to Johnny John cave there meet me there hmm?  ",
        DialogLayout.BOTTOM)
    music.play(music.melody_playable(music.magic_wand),
        music.PlaybackMode.UNTIL_DONE)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        bob gramps0
        """),
    on_overlap_tile18)

def on_overlap_tile19(sprite19, location19):
    game.show_long_text("hmm? dog you want to find hm?... how i know hm you Worry not hm help i shall hmmm go lava lake end hm meet me there HM? sound like yoda I do HMMM",
        DialogLayout.BOTTOM)
    music.play(music.melody_playable(music.magic_wand),
        music.PlaybackMode.UNTIL_DONE)
    tiles.set_tile_at(location19, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        bob gramps
        """),
    on_overlap_tile19)

def on_overlap_tile20(sprite20, location20):
    game.show_long_text("HM GOOD HM YOU HAVE BEAT THE GRAMPS DOMAIN HARD MODE ",
        DialogLayout.BOTTOM)
    music.play(music.melody_playable(music.magic_wand),
        music.PlaybackMode.UNTIL_DONE)
    tiles.set_tile_at(location20, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        bob gramps3
        """),
    on_overlap_tile20)

def on_overlap_tile21(sprite21, location21):
    game.show_long_text(" GO TO THE KING BEHIND IF YOU DO GRAMPS",
        DialogLayout.BOTTOM)
    tiles.set_tile_at(location21, assets.tile("""
        myTile0
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile35
        """),
    on_overlap_tile21)

def on_overlap_tile22(sprite22, location22):
    info.change_score_by(1)
    tiles.set_tile_at(location22, assets.tile("""
        myTile0
        """))
    music.play(music.melody_playable(music.ba_ding),
        music.PlaybackMode.IN_BACKGROUND)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        coin
        """),
    on_overlap_tile22)

jump = False
Jackson: Sprite = None
game.show_long_text("One day in Johnny land someone call Jackson was sleeping with his dog noodles,then suddenly the king of the land jumped though the window and kidnapped noodles,the king ran to somewhere and Jackson chased after him.",
    DialogLayout.FULL)
game.show_long_text("to save noodle steal some johnny coins on the way also press A to jump and press A two time to double jump",
    DialogLayout.CENTER)
Jackson = sprites.create(assets.image("""
    jackson
    """), SpriteKind.player)
controller.move_sprite(Jackson, 100, 0)
Jackson.ay = 500
scene.camera_follow_sprite(Jackson)
info.set_life(40)
info.set_score(0)
tiles.set_current_tilemap(tilemap("""
    level3
    """))