// Copyright Epic Games, Inc. All Rights Reserved.

using UnrealBuildTool;

public class Jarvis_Intake : ModuleRules
{
	public Jarvis_Intake(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

		PublicDependencyModuleNames.AddRange(new string[] {
			"Core",
			"CoreUObject",
			"Engine",
			"InputCore",
			"EnhancedInput",
			"AIModule",
			"StateTreeModule",
			"GameplayStateTreeModule",
			"UMG",
			"Slate"
		});

		PrivateDependencyModuleNames.AddRange(new string[] { });

		PublicIncludePaths.AddRange(new string[] {
			"Jarvis_Intake",
			"Jarvis_Intake/Variant_Platforming",
			"Jarvis_Intake/Variant_Platforming/Animation",
			"Jarvis_Intake/Variant_Combat",
			"Jarvis_Intake/Variant_Combat/AI",
			"Jarvis_Intake/Variant_Combat/Animation",
			"Jarvis_Intake/Variant_Combat/Gameplay",
			"Jarvis_Intake/Variant_Combat/Interfaces",
			"Jarvis_Intake/Variant_Combat/UI",
			"Jarvis_Intake/Variant_SideScrolling",
			"Jarvis_Intake/Variant_SideScrolling/AI",
			"Jarvis_Intake/Variant_SideScrolling/Gameplay",
			"Jarvis_Intake/Variant_SideScrolling/Interfaces",
			"Jarvis_Intake/Variant_SideScrolling/UI"
		});

		// Uncomment if you are using Slate UI
		// PrivateDependencyModuleNames.AddRange(new string[] { "Slate", "SlateCore" });

		// Uncomment if you are using online features
		// PrivateDependencyModuleNames.Add("OnlineSubsystem");

		// To include OnlineSubsystemSteam, add it to the plugins section in your uproject file with the Enabled attribute set to true
	}
}
