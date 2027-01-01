import os

def w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

w("src/main/java/com/dreamcore/mod/DreamcoreMod.java", """package com.dreamcore.mod;

import com.dreamcore.mod.block.ModBlocks;
import com.dreamcore.mod.entity.ModEntities;
import com.dreamcore.mod.item.ModItems;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.entity.EntityAttributeCreationEvent;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.RegistryObject;

@Mod(DreamcoreMod.MOD_ID)
public class DreamcoreMod {
    public static final String MOD_ID = "dreamcoremod";

    public static final ResourceKey<Level> PASTEL_MEADOW = ResourceKey.create(Registries.DIMENSION, new ResourceLocation(MOD_ID, "pastel_meadow"));
    public static final ResourceKey<Level> POOLROOMS = ResourceKey.create(Registries.DIMENSION, new ResourceLocation(MOD_ID, "poolrooms"));
    public static final ResourceKey<Level> YELLOW_HALLS = ResourceKey.create(Registries.DIMENSION, new ResourceLocation(MOD_ID, "yellow_halls"));
    public static final ResourceKey<Level> ENDLESS_PLAYGROUND = ResourceKey.create(Registries.DIMENSION, new ResourceLocation(MOD_ID, "endless_playground"));
    public static final ResourceKey<Level> BLUE_SCREEN = ResourceKey.create(Registries.DIMENSION, new ResourceLocation(MOD_ID, "blue_screen"));

    public static final DeferredRegister<CreativeModeTab> CREATIVE_TABS = DeferredRegister.create(Registries.CREATIVE_MODE_TAB, MOD_ID);

    public static final RegistryObject<CreativeModeTab> DREAMCORE_TAB = CREATIVE_TABS.register("dreamcore_tab",
            () -> CreativeModeTab.builder()
                    .icon(() -> new ItemStack(ModItems.STARLIGHT_PILLOW.get()))
                    .title(Component.translatable("creativetab.dreamcore_tab"))
                    .displayItems((params, output) -> {
                        output.accept(ModBlocks.VIVID_GRASS.get());
                        output.accept(ModBlocks.POOL_TILE_WHITE.get());
                        output.accept(ModBlocks.POOL_TILE_BLUE.get());
                        output.accept(ModBlocks.DAMP_CARPET.get());
                        output.accept(ModBlocks.YELLOW_WALLPAPER.get());
                        output.accept(ModBlocks.PLAY_PLASTIC_RED.get());
                        output.accept(ModBlocks.PLAY_PLASTIC_BLUE.get());
                        output.accept(ModBlocks.BALL_PIT_BLOCK.get());
                        output.accept(ModBlocks.NEON_HUM_BLOCK.get());
                        output.accept(ModBlocks.MISSING_CHECKER_BLOCK.get());
                        output.accept(ModBlocks.CRT_TV.get());
                        output.accept(ModItems.STARLIGHT_PILLOW.get());
                        output.accept(ModItems.LIMINAL_KEY.get());
                        output.accept(ModItems.ARCADE_TICKET.get());
                        output.accept(ModItems.VHS_CAMCORDER.get());
                        output.accept(ModItems.ROTARY_PHONE.get());
                        output.accept(ModItems.CRACKED_MIRROR.get());
                        output.accept(ModItems.PORTABLE_NEON.get());
                        output.accept(ModItems.GUMMY_STAR.get());
                        output.accept(ModItems.PASTEL_JUICE_BOX.get());
                        output.accept(ModItems.WATCHER_EGG.get());
                        output.accept(ModItems.JELLY_EGG.get());
                        output.accept(ModItems.MANNEQUIN_EGG.get());
                        output.accept(ModItems.STALKER_EGG.get());
                        output.accept(ModItems.BALLOON_EGG.get());
                    })
                    .build());

    public DreamcoreMod() {
        IEventBus modEventBus = FMLJavaModLoadingContext.get().getModEventBus();
        ModBlocks.BLOCKS.register(modEventBus);
        ModItems.ITEMS.register(modEventBus);
        ModEntities.ENTITIES.register(modEventBus);
        CREATIVE_TABS.register(modEventBus);
        modEventBus.addListener(this::registerAttributes);
        MinecraftForge.EVENT_BUS.addListener(this::onPlayerTick);
    }

    private void registerAttributes(EntityAttributeCreationEvent event) {
        event.put(ModEntities.THE_WATCHER.get(), ModEntities.WatcherEntity.createAttributes().build());
        event.put(ModEntities.CLOUD_JELLY.get(), ModEntities.CloudJellyEntity.createAttributes().build());
        event.put(ModEntities.FACELESS_MANNEQUIN.get(), ModEntities.MannequinEntity.createAttributes().build());
        event.put(ModEntities.STATIC_STALKER.get(), ModEntities.StaticStalkerEntity.createAttributes().build());
        event.put(ModEntities.SMILEY_BALLOON.get(), ModEntities.SmileyBalloonEntity.createAttributes().build());
    }

    private void onPlayerTick(TickEvent.PlayerTickEvent event) {
        if (!event.player.level().isClientSide && event.phase == TickEvent.Phase.END && event.player.level().dimension() == POOLROOMS) {
            event.player.addEffect(new MobEffectInstance(MobEffects.WATER_BREATHING, 40, 0, false, false));
            event.player.addEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 40, 0, false, false));
        }
    }
}
""")

dims = {
    "pastel_meadow": ("false", "true", "0.9", "dreamcoremod:vivid_grass", "dreamcoremod:pool_tile_white", "dreamcoremod:pool_tile_white"),
    "poolrooms": ("true", "false", "0.5", "minecraft:water", "dreamcoremod:pool_tile_blue", "dreamcoremod:pool_tile_white"),
    "yellow_halls": ("true", "false", "0.55", "dreamcoremod:yellow_wallpaper", "dreamcoremod:damp_carpet", "dreamcoremod:yellow_wallpaper"),
    "endless_playground": ("false", "true", "0.85", "dreamcoremod:play_plastic_blue", "dreamcoremod:ball_pit_block", "dreamcoremod:play_plastic_red"),
    "blue_screen": ("false", "true", "0.95", "minecraft:air", "dreamcoremod:missing_checker_block", "dreamcoremod:missing_checker_block")
}

for name, (ceiling, sky, light, top, mid, bot) in dims.items():
    w(f"src/main/resources/data/dreamcoremod/dimension_type/{name}.json", f"""{{
  "ultrawarm": false, "natural": true, "piglin_safe": false, "respawn_anchor_works": true,
  "bed_works": true, "has_raids": false, "has_skylight": {sky}, "has_ceiling": {ceiling},
  "coordinate_scale": 1.0, "ambient_light": {light}, "fixed_time": 6000, "logical_height": 256,
  "effects": "minecraft:overworld", "infiniburn": "#minecraft:infiniburn_overworld",
  "min_y": 0, "height": 256, "monster_spawn_light_level": 0, "monster_spawn_block_light_limit": 0
}}
""")
    w(f"src/main/resources/data/dreamcoremod/dimension/{name}.json", f"""{{
  "type": "dreamcoremod:{name}",
  "generator": {{
    "type": "minecraft:flat",
    "settings": {{
      "biome": "minecraft:plains", "lakes": false, "features": false,
      "layers": [
        {{ "block": "minecraft:bedrock", "height": 1 }},
        {{ "block": "{bot}", "height": 3 }},
        {{ "block": "{mid}", "height": 2 }},
        {{ "block": "{top}", "height": 1 }}
      ],
      "structure_overrides": []
    }}
  }}
}}
""")

print("ETAPE 5 TERMINEE : DreamcoreMod.java et les 5 dimensions sont crees !")
