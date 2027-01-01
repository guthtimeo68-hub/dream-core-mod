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
    public static final RegistryObject<CreativeModeTab> DREAMCORE_TAB = CREATIVE_TABS.register("dreamcore_tab", () -> CreativeModeTab.builder()
            .icon(() -> new ItemStack(ModItems.STARLIGHT_PILLOW.get()))
            .title(Component.translatable("creativetab.dreamcore_tab"))
            .displayItems((p, o) -> {
                ModBlocks.BLOCKS.getEntries().forEach(b -> o.accept(b.get()));
                ModItems.ITEMS.getEntries().forEach(i -> o.accept(i.get()));
            }).build());

    public DreamcoreMod() {
        IEventBus bus = FMLJavaModLoadingContext.get().getModEventBus();
        ModBlocks.BLOCKS.register(bus);
        ModItems.ITEMS.register(bus);
        ModEntities.ENTITIES.register(bus);
        CREATIVE_TABS.register(bus);
        bus.addListener(this::regAttrs);
        MinecraftForge.EVENT_BUS.addListener(this::onTick);
        MinecraftForge.EVENT_BUS.addListener(this::onWakeUp);
        MinecraftForge.EVENT_BUS.addListener(this::onHurt);
    }

    private void regAttrs(EntityAttributeCreationEvent e) {
        e.put(ModEntities.THE_WATCHER.get(), ModEntities.WatcherEntity.createAttributes().build());
        e.put(ModEntities.CLOUD_JELLY.get(), ModEntities.CloudJellyEntity.createAttributes().build());
        e.put(ModEntities.FACELESS_MANNEQUIN.get(), ModEntities.MannequinEntity.createAttributes().build());
        e.put(ModEntities.STATIC_STALKER.get(), ModEntities.StaticStalkerEntity.createAttributes().build());
        e.put(ModEntities.SMILEY_BALLOON.get(), ModEntities.SmileyBalloonEntity.createAttributes().build());
    }

    private static void tp(ServerPlayer sp, ResourceKey<Level> key, Block floor) {
        ServerLevel t = sp.server.getLevel(key);
        if (t != null) {
            BlockPos d = new BlockPos(0, 100, 0);
            for (int x = -2; x <= 2; x++) for (int z = -2; z <= 2; z++) {
                t.setBlockAndUpdate(d.offset(x, -1, z), floor.defaultBlockState());
                t.setBlockAndUpdate(d.offset(x, 0, z), Blocks.AIR.defaultBlockState());
                t.setBlockAndUpdate(d.offset(x, 1, z), Blocks.AIR.defaultBlockState());
            }
            sp.teleportTo(t, 0.5, 100.0, 0.5, sp.getYRot(), sp.getXRot());
            t.playSound(null, d, SoundEvents.ENDERMAN_TELEPORT, SoundSource.PLAYERS, 1.0f, 0.6f);
        }
    }

    private void onWakeUp(PlayerWakeUpEvent e) {
        if (!e.getEntity().level().isClientSide && e.getEntity() instanceof ServerPlayer sp && !e.wakeImmediately() && sp.level().dimension() == Level.OVERWORLD) {
            ResourceKey<Level> dim = null;
            Block floor = ModBlocks.VIVID_GRASS.get();
            for (BlockPos pos : BlockPos.betweenClosed(sp.blockPosition().offset(-3, -1, -3), sp.blockPosition().offset(3, 2, 3))) {
                Block b = sp.level().getBlockState(pos).getBlock();
                if (b == ModBlocks.CRT_TV.get() || b == ModBlocks.MISSING_CHECKER_BLOCK.get()) { dim = BLUE_SCREEN; floor = ModBlocks.MISSING_CHECKER_BLOCK.get(); break; }
                if (b == ModBlocks.POOL_TILE_WHITE.get() || b == ModBlocks.POOL_TILE_BLUE.get()) { dim = POOLROOMS; floor = ModBlocks.POOL_TILE_BLUE.get(); break; }
                if (b == ModBlocks.YELLOW_WALLPAPER.get() || b == ModBlocks.DAMP_CARPET.get()) { dim = YELLOW_HALLS; floor = ModBlocks.DAMP_CARPET.get(); break; }
                if (b == ModBlocks.BALL_PIT_BLOCK.get() || b == ModBlocks.PLAY_PLASTIC_RED.get() || b == ModBlocks.PLAY_PLASTIC_BLUE.get()) { dim = ENDLESS_PLAYGROUND; floor = ModBlocks.PLAY_PLASTIC_RED.get(); break; }
                if (b == ModBlocks.VIVID_GRASS.get()) { dim = PASTEL_MEADOW; floor = ModBlocks.VIVID_GRASS.get(); }
            }
            if (dim != null) {
                sp.displayClientMessage(Component.literal("\\u00a7dLa relique pr\\u00e8s de ton lit guide ton r\\u00eave..."), true);
                tp(sp, dim, floor);
            } else if (sp.isHolding(ModItems.STARLIGHT_PILLOW.get()) || sp.getRandom().nextFloat() < 0.35f) {
                sp.displayClientMessage(Component.literal("\\u00a7dTu glisses dans un r\\u00eave profond..."), true);
                tp(sp, PASTEL_MEADOW, ModBlocks.VIVID_GRASS.get());
            }
        }
    }

    private void onHurt(LivingHurtEvent e) {
        if (!e.getEntity().level().isClientSide && e.getEntity() instanceof ServerPlayer sp && e.getSource().is(DamageTypes.IN_WALL) && sp.getRandom().nextFloat() < 0.25f) {
            e.setCanceled(true);
            boolean pool = sp.getRandom().nextBoolean();
            sp.displayClientMessage(Component.literal("\\u00a78[NOCLIP] \\u00a77Tu as gliss\\u00e9 hors de la r\\u00e9alit\\u00e9..."), true);
            tp(sp, pool ? POOLROOMS : YELLOW_HALLS, pool ? ModBlocks.POOL_TILE_BLUE.get() : ModBlocks.DAMP_CARPET.get());
        }
    }

    private void onTick(TickEvent.PlayerTickEvent e) {
        if (!e.player.level().isClientSide && e.phase == TickEvent.Phase.END && e.player.level().dimension() == POOLROOMS) {
            e.player.addEffect(new MobEffectInstance(MobEffects.WATER_BREATHING, 40, 0, false, false));
            e.player.addEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 40, 0, false, false));
        }
    }
}
""")

print("ETAPE 8 TERMINEE : Reliques de sommeil et Noclip ajoutes !")
