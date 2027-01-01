import os

def w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

w("src/main/java/com/dreamcore/mod/entity/ModEntities.java", """package com.dreamcore.mod.entity;

import com.dreamcore.mod.DreamcoreMod;
import com.dreamcore.mod.item.ModItems;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.*;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

public class ModEntities {
    public static final DeferredRegister<EntityType<?>> ENTITIES = DeferredRegister.create(ForgeRegistries.ENTITY_TYPES, DreamcoreMod.MOD_ID);

    public static final RegistryObject<EntityType<WatcherEntity>> THE_WATCHER = ENTITIES.register("the_watcher", () -> EntityType.Builder.of(WatcherEntity::new, MobCategory.CREATURE).sized(0.6f, 2.2f).build("the_watcher"));
    public static final RegistryObject<EntityType<CloudJellyEntity>> CLOUD_JELLY = ENTITIES.register("cloud_jelly", () -> EntityType.Builder.of(CloudJellyEntity::new, MobCategory.CREATURE).sized(1.2f, 1.2f).build("cloud_jelly"));
    public static final RegistryObject<EntityType<MannequinEntity>> FACELESS_MANNEQUIN = ENTITIES.register("faceless_mannequin", () -> EntityType.Builder.of(MannequinEntity::new, MobCategory.CREATURE).sized(0.6f, 1.95f).build("faceless_mannequin"));
    public static final RegistryObject<EntityType<StaticStalkerEntity>> STATIC_STALKER = ENTITIES.register("static_stalker", () -> EntityType.Builder.of(StaticStalkerEntity::new, MobCategory.MONSTER).sized(0.7f, 2.0f).build("static_stalker"));
    public static final RegistryObject<EntityType<SmileyBalloonEntity>> SMILEY_BALLOON = ENTITIES.register("smiley_balloon", () -> EntityType.Builder.of(SmileyBalloonEntity::new, MobCategory.CREATURE).sized(0.8f, 1.4f).build("smiley_balloon"));

    public static class WatcherEntity extends PathfinderMob {
        public WatcherEntity(EntityType<? extends PathfinderMob> t, Level l) { super(t, l); }
        @Override protected void registerGoals() { this.goalSelector.addGoal(0, new FloatGoal(this)); this.goalSelector.addGoal(1, new LookAtPlayerGoal(this, Player.class, 32.0f)); }
        @Override public void aiStep() {
            super.aiStep();
            if (!this.level().isClientSide) {
                Player p = this.level().getNearestPlayer(this, 4.0);
                if (p != null && !p.isHolding(ModItems.VHS_CAMCORDER.get())) {
                    p.teleportTo(p.getX() + (this.random.nextDouble() - 0.5) * 30.0, p.getY() + 1.0, p.getZ() + (this.random.nextDouble() - 0.5) * 30.0);
                    this.level().playSound(null, this.blockPosition(), SoundEvents.ENDERMAN_TELEPORT, SoundSource.HOSTILE, 1.0f, 0.5f);
                    this.discard();
                }
            }
        }
        public static AttributeSupplier.Builder createAttributes() { return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 40.0).add(Attributes.MOVEMENT_SPEED, 0.0); }
    }

    public static class CloudJellyEntity extends PathfinderMob {
        public CloudJellyEntity(EntityType<? extends PathfinderMob> t, Level l) { super(t, l); this.setNoGravity(true); }
        @Override protected void registerGoals() { this.goalSelector.addGoal(1, new WaterAvoidingRandomStrollGoal(this, 0.6)); }
        @Override public void playerTouch(Player p) { super.playerTouch(p); p.setDeltaMovement(p.getDeltaMovement().x, 1.35, p.getDeltaMovement().z); p.fallDistance = 0.0f; this.level().playSound(null, this.blockPosition(), SoundEvents.SLIME_JUMP, SoundSource.NEUTRAL, 0.8f, 1.4f); }
        public static AttributeSupplier.Builder createAttributes() { return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 20.0).add(Attributes.MOVEMENT_SPEED, 0.2); }
    }

    public static class MannequinEntity extends PathfinderMob {
        public MannequinEntity(EntityType<? extends PathfinderMob> t, Level l) { super(t, l); }
        @Override protected void registerGoals() { this.goalSelector.addGoal(1, new WaterAvoidingRandomStrollGoal(this, 0.9)); this.goalSelector.addGoal(2, new RandomLookAroundGoal(this)); }
        @Override public void aiStep() {
            Player p = this.level().getNearestPlayer(this, 24.0);
            if (p != null && p.getLookAngle().normalize().dot(this.position().subtract(p.position()).normalize()) > 0.5) { this.getNavigation().stop(); return; }
            super.aiStep();
        }
        public static AttributeSupplier.Builder createAttributes() { return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 25.0).add(Attributes.MOVEMENT_SPEED, 0.28); }
    }

    public static class StaticStalkerEntity extends Monster {
        public StaticStalkerEntity(EntityType<? extends Monster> t, Level l) { super(t, l); }
        @Override protected void registerGoals() { this.goalSelector.addGoal(0, new FloatGoal(this)); this.goalSelector.addGoal(1, new MeleeAttackGoal(this, 1.1, false)); this.goalSelector.addGoal(2, new WaterAvoidingRandomStrollGoal(this, 0.8)); this.targetSelector.addGoal(1, new NearestAttackableTargetGoal<>(this, Player.class, true)); }
        @Override public void aiStep() {
            super.aiStep();
            if (!this.level().isClientSide && this.tickCount % 10 == 0) { Player p = this.level().getNearestPlayer(this, 10.0); if (p != null && p.isHolding(ModItems.VHS_CAMCORDER.get())) this.hurt(this.damageSources().magic(), 4.0f); }
        }
        public static AttributeSupplier.Builder createAttributes() { return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, 24.0).add(Attributes.MOVEMENT_SPEED, 0.26).add(Attributes.ATTACK_DAMAGE, 4.0); }
    }

    public static class SmileyBalloonEntity extends PathfinderMob {
        public SmileyBalloonEntity(EntityType<? extends PathfinderMob> t, Level l) { super(t, l); this.setNoGravity(true); }
        @Override protected void registerGoals() { this.goalSelector.addGoal(1, new LookAtPlayerGoal(this, Player.class, 16.0f)); this.goalSelector.addGoal(2, new WaterAvoidingRandomStrollGoal(this, 0.7)); }
        @Override public void aiStep() {
            super.aiStep();
            if (!this.level().isClientSide && this.tickCount % 20 == 0) { Player p = this.level().getNearestPlayer(this, 6.0); if (p != null) p.addEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 40, 0, false, false)); }
        }
        public static AttributeSupplier.Builder createAttributes() { return Mob.createMobAttributes().add(Attributes.MAX_HEALTH, 10.0).add(Attributes.MOVEMENT_SPEED, 0.22); }
    }
}
""")

w("src/main/java/com/dreamcore/mod/client/ClientModEvents.java", """package com.dreamcore.mod.client;

import com.dreamcore.mod.DreamcoreMod;
import com.dreamcore.mod.entity.ModEntities;
import net.minecraft.client.model.HumanoidModel;
import net.minecraft.client.model.geom.ModelLayers;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.HumanoidMobRenderer;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.Mob;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.EntityRenderersEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

@Mod.EventBusSubscriber(modid = DreamcoreMod.MOD_ID, bus = Mod.EventBusSubscriber.Bus.MOD, value = Dist.CLIENT)
public class ClientModEvents {
    private static <T extends Mob> HumanoidMobRenderer<T, HumanoidModel<T>> r(EntityRendererProvider.Context ctx, String name) {
        ResourceLocation tex = new ResourceLocation(DreamcoreMod.MOD_ID, "textures/entity/" + name + ".png");
        return new HumanoidMobRenderer<>(ctx, new HumanoidModel<>(ctx.bakeLayer(ModelLayers.PLAYER)), 0.5f) {
            @Override public ResourceLocation getTextureLocation(T e) { return tex; }
        };
    }

    @SubscribeEvent
    public static void registerRenderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerEntityRenderer(ModEntities.THE_WATCHER.get(), c -> r(c, "the_watcher"));
        event.registerEntityRenderer(ModEntities.CLOUD_JELLY.get(), c -> r(c, "cloud_jelly"));
        event.registerEntityRenderer(ModEntities.FACELESS_MANNEQUIN.get(), c -> r(c, "faceless_mannequin"));
        event.registerEntityRenderer(ModEntities.STATIC_STALKER.get(), c -> r(c, "static_stalker"));
        event.registerEntityRenderer(ModEntities.SMILEY_BALLOON.get(), c -> r(c, "smiley_balloon"));
    }
}
""")

print("ETAPE 4 TERMINEE : Les 5 entites et leurs renderers sont crees !")
