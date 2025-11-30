// Jarvis_IntakeCharacter.cpp
#include "Jarvis_IntakeCharacter.h"
#include "GameFramework/SpringArmComponent.h"
#include "Camera/CameraComponent.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "Kismet/GameplayStatics.h"
#include "Engine/Engine.h"

AJarvis_IntakeCharacter::AJarvis_IntakeCharacter()
{
	PrimaryActorTick.bCanEverTick = true;

	// Kamera boom
	CameraBoom = CreateDefaultSubobject<USpringArmComponent>(TEXT("CameraBoom"));
	CameraBoom->SetupAttachment(RootComponent);
	CameraBoom->TargetArmLength = 300.0f;
	CameraBoom->bUsePawnControlRotation = true;

	// Kamera
	FollowCamera = CreateDefaultSubobject<UCameraComponent>(TEXT("FollowCamera"));
	FollowCamera->SetupAttachment(CameraBoom, USpringArmComponent::SocketName);
	FollowCamera->bUsePawnControlRotation = false;

	// Rychlosti
	WalkSpeed = 600.0f;
	SprintSpeed = 1200.0f;
	bIsSprinting = false;

	GetCharacterMovement()->MaxWalkSpeed = WalkSpeed;
	GetCharacterMovement()->JumpZVelocity = 600.f;
	GetCharacterMovement()->AirControl = 0.35f;
}

void AJarvis_IntakeCharacter::BeginPlay()
{
	Super::BeginPlay();

	// Spawn efekty
	if (SpawnEffect)
	{
		UGameplayStatics::SpawnEmitterAtLocation(GetWorld(), SpawnEffect, GetActorLocation(), GetActorRotation());
	}
	if (SpawnSound)
	{
		UGameplayStatics::PlaySoundAtLocation(this, SpawnSound, GetActorLocation());
	}

	LogMessage(TEXT("Jarvis Player Spawned 🚀"));
}

void AJarvis_IntakeCharacter::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
}

void AJarvis_IntakeCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);

	PlayerInputComponent->BindAxis("MoveForward", this, &AJarvis_IntakeCharacter::MoveForward);
	PlayerInputComponent->BindAxis("MoveRight", this, &AJarvis_IntakeCharacter::MoveRight);

	PlayerInputComponent->BindAxis("Turn", this, &APawn::AddControllerYawInput);
	PlayerInputComponent->BindAxis("LookUp", this, &APawn::AddControllerPitchInput);

	PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &AJarvis_IntakeCharacter::StartJump);
	PlayerInputComponent->BindAction("Jump", IE_Released, this, &AJarvis_IntakeCharacter::StopJump);

	PlayerInputComponent->BindAction("Sprint", IE_Pressed, this, &AJarvis_IntakeCharacter::StartSprint);
	PlayerInputComponent->BindAction("Sprint", IE_Released, this, &AJarvis_IntakeCharacter::StopSprint);
}

// Pohyb
void AJarvis_IntakeCharacter::MoveForward(float Value)
{
	if (Controller && Value != 0.0f)
	{
		FRotator Rotation = Controller->GetControlRotation();
		FRotator YawRotation(0, Rotation.Yaw, 0);
		FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
		AddMovementInput(Direction, Value);
	}
}

void AJarvis_IntakeCharacter::MoveRight(float Value)
{
	if (Controller && Value != 0.0f)
	{
		FRotator Rotation = Controller->GetControlRotation();
		FRotator YawRotation(0, Rotation.Yaw, 0);
		FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
		AddMovementInput(Direction, Value);
	}
}

// Skákání
void AJarvis_IntakeCharacter::StartJump() { bPressedJump = true; }
void AJarvis_IntakeCharacter::StopJump() { bPressedJump = false; }

// Sprint
void AJarvis_IntakeCharacter::StartSprint()
{
	bIsSprinting = true;
	GetCharacterMovement()->MaxWalkSpeed = SprintSpeed;
}
void AJarvis_IntakeCharacter::StopSprint()
{
	bIsSprinting = false;
	GetCharacterMovement()->MaxWalkSpeed = WalkSpeed;
}

// Logovací funkce
void AJarvis_IntakeCharacter::LogMessage(const FString& Message)
{
	UE_LOG(LogTemp, Warning, TEXT("Jarvis Log: %s"), *Message);

	if (GEngine)
	{
		GEngine->AddOnScreenDebugMessage(-1, 5.f, FColor::Cyan, Message);
	}
}
