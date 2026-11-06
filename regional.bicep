
targetScope = 'resourceGroup'

@description('Azure region for the Web App')
param location string

@description('Name of the App Service Plan')
param appServicePlanName string = 'asp-emerald-${location}'

@description('Name of the Emerald Web App')
param webAppName string = 'emerald-resume-${location}'

resource appServicePlan 'Microsoft.Web/serverfarms@2023-12-01' = {
  name: appServicePlanName
  location: location
  sku: {
    name: 'B1'
    tier: 'Basic'
  }
  kind: 'linux'
  properties: {
    reserved: true
  }
}

resource webApp 'Microsoft.Web/sites@2023-12-01' = {
  name: webAppName
  location: location
  kind: 'app,linux'
  properties: {
    serverFarmId: appServicePlan.id
    siteConfig: {
  linuxFxVersion: 'PYTHON|3.13'
  alwaysOn: true
  appCommandLine: 'gunicorn --bind 0.0.0.0:8000 app:app'
   appSettings: [
    {
      name: 'SCM_DO_BUILD_DURING_DEPLOYMENT'
      value: 'true'
    }
  ]
}
    httpsOnly: true
  }
}
