Includes = {
	"cw/shadow.fxh"
	"cw/terrain.fxh"
	"cw/utility.fxh"
	"jomini/jomini_lighting.fxh"
	"jomini/jomini_spline.fxh"
	"jomini/jomini_province_overlays.fxh"
	"sharedconstants.fxh"
	"material_debug.fxh"
	"distance_fog.fxh"
	"coloroverlay.fxh"
	"dynamic_masks.fxh"
	"fog_of_war.fxh"
	"seasons.fxh"
}


PixelShader =
{
	TextureSampler DiffuseTexture
	{
		Ref = PdxTexture0
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler NormalTexture
	{
		Ref = PdxTexture1
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler MaterialTexture
	{
		Ref = PdxTexture2
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler MaskTexture
	{
		Ref = PdxTexture3
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookDiffuseTexture1
	{
		Ref = RoadDirtLookDiffuse0
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookNormalTexture1
	{
		Ref = RoadDirtLookNormal0
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookPropertiesTexture1
	{
		Ref = RoadDirtLookProperties0
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookDiffuseTexture2
	{
		Ref = RoadDirtLookDiffuse1
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookNormalTexture2
	{
		Ref = RoadDirtLookNormal1
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookPropertiesTexture2
	{
		Ref = RoadDirtLookProperties1
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookDiffuseTexture3
	{
		Ref = RoadDirtLookDiffuse2
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookNormalTexture3
	{
		Ref = RoadDirtLookNormal2
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookPropertiesTexture3
	{
		Ref = RoadDirtLookProperties2
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookDiffuseTexture4
	{
		Ref = RoadDirtLookDiffuse3
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookNormalTexture4
	{
		Ref = RoadDirtLookNormal3
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtLookPropertiesTexture4
	{
		Ref = RoadDirtLookProperties3
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Wrap"
		SampleModeV = "Wrap"
	}
	TextureSampler RoadDirtMaterialLooksTexture
	{
		Ref = RoadDirtMaterialLooks
		MagFilter = "Point"
		MinFilter = "Point"
		MipFilter = "Point"
		SampleModeU = "Clamp"
		SampleModeV = "Clamp"
	}

	TextureSampler EnvironmentMap
	{
		Ref = JominiEnvironmentMap
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Clamp"
		SampleModeV = "Clamp"
		Type = "Cube"
	}
	TextureSampler ShadowTexture
	{
		Ref = PdxShadowmap
		MagFilter = "Linear"
		MinFilter = "Linear"
		MipFilter = "Linear"
		SampleModeU = "Clamp"
		SampleModeV = "Clamp"
		CompareFunction = less_equal
		SamplerType = "Compare"
	}

	Code
	[[
		static const float DETAIL_INDEX_TEXTURE_SCALE = 255.0;

		float4 GetRoadDirtMaterialLook( float DetailIndex )
		{
			int MaterialIndex = int( round( DetailIndex * DETAIL_INDEX_TEXTURE_SCALE ) );
			return PdxTex2DLoad0( RoadDirtMaterialLooksTexture, int2( MaterialIndex, 0 ) );
		}

		void AddRoadDirtDetailTexelLooks( inout float4 LookWeights, inout float TotalWeight, float2 DetailCoordinates, float Factor )
		{
			float4 DetailIndex = PdxTex2DLod0( DetailIndexTexture, DetailCoordinates );
			float4 DetailMask = PdxTex2DLod0( DetailMaskTexture, DetailCoordinates ) * Factor;
			TotalWeight += dot( DetailMask, vec4( 1.0 ) );
			LookWeights += GetRoadDirtMaterialLook( DetailIndex.x ) * DetailMask.x;
			LookWeights += GetRoadDirtMaterialLook( DetailIndex.y ) * DetailMask.y;
			LookWeights += GetRoadDirtMaterialLook( DetailIndex.z ) * DetailMask.z;
			LookWeights += GetRoadDirtMaterialLook( DetailIndex.w ) * DetailMask.w;
		}

		float4 GetRoadDirtLookWeights( float2 WorldSpacePosXZ )
		{
			float2 DetailCoordinates = WorldSpacePosXZ * _WorldSpaceToDetail;
			float2 DetailCoordinatesScaled = DetailCoordinates * _DetailTextureSize;
			float2 DetailCoordinatesScaledFloored = floor( DetailCoordinatesScaled );
			float2 DetailCoordinatesFrac = DetailCoordinatesScaled - DetailCoordinatesScaledFloored;
			DetailCoordinates = DetailCoordinatesScaledFloored * _DetailTexelSize + _DetailTexelSize * 0.5;

			float4 Factors = float4(
				( 1.0 - DetailCoordinatesFrac.x ) * ( 1.0 - DetailCoordinatesFrac.y ),
				DetailCoordinatesFrac.x * ( 1.0 - DetailCoordinatesFrac.y ),
				( 1.0 - DetailCoordinatesFrac.x ) * DetailCoordinatesFrac.y,
				DetailCoordinatesFrac.x * DetailCoordinatesFrac.y
			);

			float TotalWeight = 0.0;
			float4 LookWeights = vec4( 0.0 );
			AddRoadDirtDetailTexelLooks( LookWeights, TotalWeight, DetailCoordinates, Factors.x );
			AddRoadDirtDetailTexelLooks( LookWeights, TotalWeight, DetailCoordinates + float2( _DetailTexelSize.x, 0.0 ), Factors.y );
			AddRoadDirtDetailTexelLooks( LookWeights, TotalWeight, DetailCoordinates + float2( 0.0, _DetailTexelSize.y ), Factors.z );
			AddRoadDirtDetailTexelLooks( LookWeights, TotalWeight, DetailCoordinates + _DetailTexelSize, Factors.w );

			return TotalWeight > 0.0 ? LookWeights / TotalWeight : vec4( 0.0 );
		}

		void AddRoadDirtLook( inout float4 Diffuse, inout float4 Properties, in PdxTextureSampler2D LookDiffuse, in PdxTextureSampler2D LookProperties, float Weight, float2 UV, float2 ddx, float2 ddy )
		{
			if ( Weight > 0.0 )
			{
				Diffuse += PdxTex2DGrad( LookDiffuse, UV, ddx, ddy ) * Weight;
				Properties += PdxTex2DGrad( LookProperties, UV, ddx, ddy ) * Weight;
			}
		}

		void ApplyRoadDirtLooks( inout float4 Diffuse, inout float4 Properties, float4 Weights, float2 UV, float2 ddx, float2 ddy )
		{
			float BaseWeight = 1.0 - dot( Weights, vec4( 1.0 ) );
			Diffuse *= BaseWeight;
			Properties *= BaseWeight;
			AddRoadDirtLook( Diffuse, Properties, RoadDirtLookDiffuseTexture1, RoadDirtLookPropertiesTexture1, Weights.x, UV, ddx, ddy );
			AddRoadDirtLook( Diffuse, Properties, RoadDirtLookDiffuseTexture2, RoadDirtLookPropertiesTexture2, Weights.y, UV, ddx, ddy );
			AddRoadDirtLook( Diffuse, Properties, RoadDirtLookDiffuseTexture3, RoadDirtLookPropertiesTexture3, Weights.z, UV, ddx, ddy );
			AddRoadDirtLook( Diffuse, Properties, RoadDirtLookDiffuseTexture4, RoadDirtLookPropertiesTexture4, Weights.w, UV, ddx, ddy );
		}

		void AddRoadDirtLookNormal( inout float3 Normal, in PdxTextureSampler2D LookNormal, float Weight, float3 TerrainNormal, float3 Tangent, float2 UV, float2 ddx, float2 ddy )
		{
			if ( Weight > 0.0 )
			{
				Normal += JominiFlatSplineSampleNormal( LookNormal, TerrainNormal, Tangent, UV, ddx, ddy ) * Weight;
			}
		}

		float3 ApplyRoadDirtLookNormals( float3 Normal, float4 Weights, float3 TerrainNormal, float3 Tangent, float2 UV, float2 ddx, float2 ddy )
		{
			Normal *= 1.0 - dot( Weights, vec4( 1.0 ) );
			AddRoadDirtLookNormal( Normal, RoadDirtLookNormalTexture1, Weights.x, TerrainNormal, Tangent, UV, ddx, ddy );
			AddRoadDirtLookNormal( Normal, RoadDirtLookNormalTexture2, Weights.y, TerrainNormal, Tangent, UV, ddx, ddy );
			AddRoadDirtLookNormal( Normal, RoadDirtLookNormalTexture3, Weights.z, TerrainNormal, Tangent, UV, ddx, ddy );
			AddRoadDirtLookNormal( Normal, RoadDirtLookNormalTexture4, Weights.w, TerrainNormal, Tangent, UV, ddx, ddy );
			return normalize( Normal );
		}

		float4 GetPixelColor(
			VS_SPLINE_OUTPUT Input,
			float2 UV,
			float2 ddx,
			float2 ddy,
			float EdgeOpacityThresholdInWorldSpace,
			float MaskValue )
		{
			float4 Diffuse;
			float4 Properties;
			float3 Normal;

			float2 MapCoords = Input.WorldSpacePos.xz * _WorldSpaceToTerrain0To1;
			float2 ProvinceCoords = Input.WorldSpacePos.xz / _ProvinceMapSize;

			// Fully faded splines cannot pass the original alpha clip.
			if ( _FlatmapLerp == 1.0f )
			{
				clip( -1.0f );
				return vec4( 0.0f );
			}

			// Using ddx and ddy because there is a code path that supportes stacking texture on top
			// Which results in discontinuties in texture lookup if we don't use ddx, ddy
			Diffuse = PdxTex2DGrad( DiffuseTexture, UV, ddx, ddy );

			#ifdef ROAD_DIRT_LOOKS
				Properties = PdxTex2DGrad( MaterialTexture, UV, ddx, ddy );
				float4 RoadDirtLookWeights = GetRoadDirtLookWeights( Input.WorldSpacePos.xz );
				ApplyRoadDirtLooks( Diffuse, Properties, RoadDirtLookWeights, UV, ddx, ddy );
			#endif

			// Alpha
			Diffuse.a *= MaskValue;
			Diffuse.a *= JominiFlatSplineEdgeOpacity( Input.UV.x / UVScale, Input.MaxU / UVScale, EdgeOpacityThresholdInWorldSpace);
			Diffuse.a *= 1.0f - _FlatmapLerp;	// Flat map fade
			clip( Diffuse.a - 0.0001f );
			#ifndef ROAD_DIRT_LOOKS
				Properties = PdxTex2DGrad( MaterialTexture, UV, ddx, ddy );
			#endif


			// Normals
			float3 TerrainNormal = CalculateNormal( Input.WorldSpacePos.xz );	// Terrain normals
			float3 RoadNormal = JominiFlatSplineSampleNormal( NormalTexture, normalize( TerrainNormal ), normalize( Input.Tangent ), UV, ddx, ddy);	// Using the terrain normal works fine here
			#ifdef ROAD_DIRT_LOOKS
				RoadNormal = ApplyRoadDirtLookNormals( RoadNormal, RoadDirtLookWeights, normalize( TerrainNormal ), normalize( Input.Tangent ), UV, ddx, ddy );
			#endif
			Normal = RoadNormal;

			MATERIAL_DEBUG_TEXTURES( Diffuse, Properties, UV, DiffuseTexture );
			MATERIAL_DEBUG_TANGENT_NORMAL( RoadNormal, normalize( TerrainNormal ) );

			// Dynamic mask
			ApplyDevastationRoads( Diffuse, Input.WorldSpacePos.xz );

			// Gated with the rest of the seasons: low spec draws no terrain snow, and snowy roads on bare ground would read as a bug.
			#ifndef LOW_QUALITY_SHADERS
				ApplySeasonsRoad( Diffuse, Input.WorldSpacePos );
			#endif

			#ifndef LOW_QUALITY_SHADERS
				float IridescenceMask = 0.0f;
				float TempAlpha = Diffuse.a;	// Can use terrain pollution function if storing alpha
				ApplyPollutionMaterial( Diffuse, TerrainNormal, Properties, Input.WorldSpacePos.xz, IridescenceMask );
				Diffuse.a = TempAlpha;
			#endif

			// Color overlay
			float3 ColorOverlay;
			float PreLightingBlend;
			float PostLightingBlend;
			GameProvinceOverlayAndBlend( ProvinceCoords, Input.WorldSpacePos, ColorOverlay, PreLightingBlend, PostLightingBlend );
			Diffuse.rgb = ApplyColorOverlay( Diffuse.rgb, ColorOverlay, PreLightingBlend );

			// Properties and color
			float3 Color = Diffuse.rgb;
			Properties.a = ScaleRoughnessByDistance( Properties.a, Input.WorldSpacePos );

			MATERIAL_DEBUG_SHADED( Diffuse.rgb, Properties.a, Normal );
			SMaterialProperties MaterialProps = GetMaterialProperties( Diffuse.rgb, Normal, Properties.a, Properties.g, Properties.b );
			SLightingProperties LightingProps = GetSunLightingProperties( Input.WorldSpacePos, ShadowTexture );
			#ifndef LOW_QUALITY_SHADERS
				Color = CalculateSunLighting( MaterialProps, LightingProps, EnvironmentMap );
			#endif

			// Effects, post light
			Color = ApplyColorOverlay( Color, ColorOverlay, PostLightingBlend );
			Color = ApplyFogOfWar( Color, Input.WorldSpacePos );
			Color = GameApplyDistanceFog( Color, Input.WorldSpacePos );

			// Province Highlight
			Color = ApplyHighlight( Color, ProvinceCoords );

			DebugReturn( Color, MaterialProps, LightingProps, EnvironmentMap );
			MATERIAL_DEBUG_APPLY( Color );
			return float4( Color.rgb, Diffuse.a );
		}

		float4 GetPixelColorWithMaskApplied(
			VS_SPLINE_OUTPUT Input,
			int MaskIndex)
		{
			float2 UV = Input.UV;
			float2 dx=float2(0,0), dy=float2(0,0);

			dx = ddx(UV);
			dy = ddy(UV);

			float2 Mask = float2(1,1);
			Mask = JominiFlatSplineSampleMask( MaskTexture, Input );

			return GetPixelColor( Input, UV, dx, dy, 0, Mask[MaskIndex] );
		}

	]]

	MainCode Background
	{
		Input = "VS_SPLINE_OUTPUT"
		Output = "PDX_COLOR"
		Code
		[[
			PDX_MAIN
			{
				//clip(-1);
				return GetPixelColorWithMaskApplied( Input, 0 );
			}
		]]
	}

	MainCode Foreground
	{
		Input = "VS_SPLINE_OUTPUT"
		Output = "PDX_COLOR"
		Code
		[[

			PDX_MAIN
			{
				//clip(-1);
				return GetPixelColorWithMaskApplied( Input, 1 );
			}
		]]
	}

	MainCode StackedTexturesPass
	{
		Input = "VS_SPLINE_OUTPUT"
		Output = "PDX_COLOR"
		Code
		[[

			PDX_MAIN
			{
				//clip(-1);
				float2 UV = Input.UV;
				float2 dx=float2(0,0), dy=float2(0,0);

				JominiFlatSplineStackedUV( Input, 8, UV, dx, dy );

				return GetPixelColor( Input, UV, dx, dy, 1.2, 1 );
			}
		]]
	}

	MainCode SingleTexturePass
	{
		Input = "VS_SPLINE_OUTPUT"
		Output = "PDX_COLOR"
		Code
		[[

			PDX_MAIN
			{
				//clip(-1);
				float2 UV = Input.UV;
				float2 dx=float2(0,0), dy=float2(0,0);

				dx = ddx(UV);
				dy = ddy(UV);

				return GetPixelColor( Input, UV, dx, dy, 1.2, 1 );
			}
		]]
	}
}

BlendState BlendState
{
	BlendEnable = yes
	SourceBlend = "src_alpha"
	DestBlend = "inv_src_alpha"
	WriteMask = "RED|GREEN|BLUE"
}

#// Avoid rendering roads under terrain
RasterizerState RasterizerState
{
	DepthBias = -2000
	SlopeScaleDepthBias = -10
}

DepthStencilState DepthStencilState
{
	DepthWriteEnable = no
}

Effect Background
{
	VertexShader = "VS_Splines"
	PixelShader = "Background"
}
Effect Foreground
{
	VertexShader = "VS_Splines"
	PixelShader = "Foreground"
}

Effect StackedTexturesPass
{
	VertexShader = "VS_Splines"
	PixelShader = "StackedTexturesPass"
}
Effect SingleTexturePass
{
	VertexShader = "VS_Splines"
	PixelShader = "SingleTexturePass"
}
Effect DirtRoadPass
{
	VertexShader = "VS_Splines"
	PixelShader = "SingleTexturePass"
	Defines = { "ROAD_DIRT_LOOKS" }
}
