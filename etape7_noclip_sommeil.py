import os

def w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

w("src/main/java/com/dreamcore/mod/DreamcoreMod.java", """package com.dreamcore.mod;

import com.dreamcore.mod.block.ModBlocks;
import com.dreamcore.mod.entity.ModEntities;
import com.dreamcore.mod.item.ModItems;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.damagesource.DamageTypes;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.entity.EntityAttributeCreationEvent;
import net.minecraftforge.event.entity.living.LivingHurtEvent;
import net.minecraftforge.event.entity.player.PlayerWakeUpEvent;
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
        MinecraftForge.EVENT_BUS.addListener(this::onPlayerWakeUp);
        MinecraftForge.EVENT_BUS.addListener(this::onLivingHurt);
    }

    private void registerAttributes(EntityAttributeCreationEvent event) {
        event.put(ModEntities.THE_WATCHER.get(), ModEntities.WatcherEntity.createAttributes().build());
        event.put(ModEntities.CLOUD_JELLY.get(), ModEntities.CloudJellyEntity.createAttributes().build());
        event.put(ModEntities.FACELESS_MANNEQUIN.get(), ModEntities.MannequinEntity.createAttributes().build());
        event.put(ModEntities.STATIC_STALKER.get(), ModEntities.StaticStalkerEntity.createAttributes().build());
        event.put(ModEntities.SMILEY_BALLOON.get(), ModEntities.SmileyBalloonEntity.createAttributes().build());
    }

    private static void safeTeleport(ServerPlayer sp, ResourceKey<Level> key, Block floor) {
        ServerLevel target = sp.server.getLevel(key);
        if (target != null) {
            BlockPos d = new BlockPos(0, 100, 0);
            for (int x = -2; x <= 2; x++) for (int z = -2; z <= 2; z++) {
                target.setBlockAndUpdate(d.offset(x, -1, z), floor.defaultBlockState());
                target.setBlockAndUpdate(d.offset(x, 0, z), Blocks.AIR.defaultBlockState());
                target.setBlockAndUpdate(d.offset(x, 1, z), Blocks.AIR.defaultBlockState());
            }
            sp.teleportTo(target, 0.5, 100.0, 0.5, sp.getYRot(), sp.getXRot());
            target.playSound(null, d, SoundEvents.ENDERMAN_TELEPORT, SoundSource.PLAYERS, 1.0f, 0.6f);
        }
    }

    private void onPlayerWakeUp(PlayerWakeUpEvent event) {
        if (!event.getEntity().level().isClientSide && event.getEntity() instanceof ServerPlayer sp) {
            if (!event.wakeImmediately() && sp.level().dimension() == Level.OVERWORLD) {
                boolean hasPillow = sp.isHolding(ModItems.STARLIGHT_PILLOW.get());
                if (hasPillow || sp.getRandom().nextFloat() < 0.35f) {
                    sp.displayClientMessage(Component.literal("\\u00a7dTu glisses dans un r\\u00eave profond..."), true);
                    safeTeleport(sp, PASTEL_MEADOW, ModBlocks.VIVID_GRASS.get());
                }
            }
        }
    }

    private void onLivingHurt(LivingHurtEvent event) {
        if (!event.getEntity().level().isClientSide && event.getEntity() instanceof ServerPlayer sp) {
            if (event.getSource().is(DamageTypes.IN_WALL) && sp.getRandom().nextFloat() < 0.25f) {
                event.setCanceled(true);
                boolean toPool = sp.getRandom().nextBoolean();
                sp.displayClientMessage(Component.literal("\\u00a78[NOCLIP] \\u00a77Tu as gliss\\u00e9 hors de la r\\u00e9alit\\u00e9..."), true);
                safeTeleport(sp, toPool ? POOLROOMS : YELLOW_HALLS, toPool ? ModBlocks.POOL_TILE_BLUE.get() : ModBlocks.DAMP_CARPET.get());
            }
        }
    }

    private void onPlayerTick(TickEvent.PlayerTickEvent event) {
        if (!event.player.level().isClientSide && event.phase == TickEvent.Phase.END && event.player.level().dimension() == POOLROOMS) {
            event.player.addEffect(new MobEffectInstance(MobEffects.WATER_BREATHING, 40, 0, false, false));
            event.player.addEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 40, 0, false, false));
        }
    }
}
""")

print("ETAPE 7 TERMINEE : Sommeil vers le Reve Pastel + Noclip dans les murs ajoutes !")
