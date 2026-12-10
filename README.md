# Altar 0.2.0 — experimental input and visual repair
Target: Minecraft Java 26.3 / Fabric API / Java 25. Not runtime tested. Replace v0.1.0; don't install both.
This is a repair of the previous data-driven recreation, NOT a native or exact Paper port. All 31 item IDs and 50 numbered ability functions retained; original binding and cooldown values mapped. Existing main/offhand/armor items are refreshed in place; new crafts use original base materials and cheaper inputs. No original assets are included. Original pack uses custom model data; matching values assigned, but actual asset routing on 26.3 is not verified.
Right-click support uses vanilla using_item advancements. Omen spear needs a manual numbered trigger if its vanilla use doesn't fire the advancement. F still swaps actual hands; cancellation needs native Java events. Holding right click can reattempt on cooldown.
PvP remains opt-in and persists; to enable on a PvP test server, run /function altar_fabric:pvp_on. It is separate from server.properties and does not implement team or region rules.
Tests: /datapack list, /function altar_fabric:diagnose, /function altar_fabric:give/hyperion, /trigger altar_power set 1. Test on zombie at eye height; then test F and Shift+F, then right-click with Dragonrend. For player damage, enable PvP in the test world only.
Original kill progression, native inventory GUIs, exact projectiles, grapples, reflect, knockback, timed clouds, illusions, copper mining and armor mechanics remain incomplete. Original pack link: https://modrinth.com/plugin/altar-smp-s3 (creator Discord).

## Binding reference
| Item | Slot | Ability | Original input | Cooldown |
|---|---:|---|---|---:|
| tidebreaker | 1 | stormcall | RIGHT_CLICK | 40 |
| tidebreaker | 2 | rising_tide | OFFHAND | 50 |
| ancient_blade | 1 | echolocation | SNEAK_RIGHT_CLICK | 20 |
| ancient_blade | 2 | presence | OFFHAND | 30 |
| ancient_blade | 3 | unyielding_darkness | RIGHT_CLICK | 45 |
| wither_symbiote | 1 | symbiote_infection | RIGHT_CLICK | 25 |
| wither_symbiote | 2 | symbiote_rampage | OFFHAND | 60 |
| omen | 1 | vault_omen | SNEAK_RIGHT_CLICK | 35 |
| omen | 2 | ominous_conjuring | OFFHAND | 50 |
| dragonrend | 1 | hypersonic_slash | RIGHT_CLICK | 40 |
| dragonrend | 2 | infinite_void | OFFHAND | 60 |
| cutlass | 1 | thousand_cuts | OFFHAND | 15 |
| cutlass | 2 | parry | SNEAK_OFFHAND | 30 |
| windweaver | 1 | wind_leap | OFFHAND | 15 |
| windweaver | 2 | windgust | SNEAK_OFFHAND | 15 |
| echo | 1 | sonic_blast | OFFHAND | 40 |
| echo | 2 | echo_shriek | SNEAK_OFFHAND | 60 |
| frost_scythe | 1 | scythe_throw | OFFHAND | 30 |
| frost_scythe | 2 | command_of_ice | SNEAK_OFFHAND | 45 |
| paladin_axe | 1 | earthshatter | OFFHAND | 45 |
| paladin_axe | 2 | stalwart_absorption | SNEAK_OFFHAND | 45 |
| withered_bone | 1 | wither_leap | OFFHAND | 10 |
| withered_bone | 2 | wither_cleansing | SNEAK_OFFHAND | 30 |
| hyperion | 1 | holy_lance | OFFHAND | 60 |
| hyperion | 2 | scorching | SNEAK_OFFHAND | 30 |
| nightpiercer | 1 | crimson_bite | OFFHAND | 60 |
| nightpiercer | 2 | transformation | SNEAK_OFFHAND | 30 |
| crazy_slots | 1 | slot_spin | RIGHT_CLICK | 60 |
| bone_blade | 1 | skeletal_leap | OFFHAND | 30 |
| bone_blade | 2 | bone_cage | SNEAK_OFFHAND | 60 |
| pure_blade | 1 | shade_soul | OFFHAND | 45 |
| pure_blade | 2 | cyclone_slash | SNEAK_OFFHAND | 30 |
| earth_gauntlet | 1 | meteor_strike | OFFHAND | 30 |
| earth_gauntlet | 2 | landslide | SNEAK_OFFHAND | 18 |
| shadow_blade | 1 | shadow_daggers | OFFHAND | 20 |
| shadow_blade | 2 | shadow_leap | SNEAK_OFFHAND | 30 |
| eclipse | 1 | solar_inferno | OFFHAND | 40 |
| eclipse | 2 | solar_leap | SNEAK_OFFHAND | 30 |
| eclipse | 3 | moonlit_stars | OFFHAND | 40 |
| eclipse | 4 | moonlit_shadows | SNEAK_OFFHAND | 30 |
| bloodlust | 1 | bloodhook | OFFHAND | 30 |
| bloodlust | 2 | blood_trail | SNEAK_OFFHAND | 60 |
| knightfall | 1 | grappling_hook | OFFHAND | 10 |
| knightfall | 2 | hammer_throw | SNEAK_OFFHAND | 30 |
| vulcan_crossbow | 1 | vulcans_wrath | OFFHAND | 45 |
| striker | 1 | stab_shot | OFFHAND | 60 |
| striker | 2 | orbital_shot | SNEAK_OFFHAND | 120 |
| nuke_remote | 1 | nuke | RIGHT_CLICK | 1800 |
| pale_cannon | 1 | pale_roots | OFFHAND | 30 |
| illusion_wand | 1 | captured_ability | OFFHAND | 0 |

## Build artifact
The experimental JAR is not committed yet. Expected filename: `altar-arsenal-0.2.0-mc26.3-experimental.jar`.

SHA-256: `2c6c6d0fb704cdb8d2a03cbc783bc4d683785d3a1b8f11ee9c86919f9a72b033`.
